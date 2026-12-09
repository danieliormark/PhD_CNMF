# Author blocks in article×article co-authorship (ticket 107; owner 2026-12-09: "you can make the analysis you rproposed
# related to count the trial's authors with 3 or more articles and the share of co-authorship tie weight their blocks
# carry, overall and between dimensions 1 and 2"; RL-528). Saved build and saved stage-2 fits only; output = counts and
# shares, no person identifiers (author data stay on RDS).
#
# Decomposition. The article×article tie weight (chunk12v3 P5, decided 2026-10-27 / 2026-11-01) is
#   x_AB = [sum over persons p on both A and B of g_p] / |S_A ∪ S_B| / (s_A s_B)^(1/4),   g_p = 1 / (n_p - 1),
# n_p = the person's number of trial articles, S_A = A's kept bylines, s = Euclidean norm of the article's row before the
# last step. Every factor after the sum is the cell's own, so x_AB splits exactly over the shared persons:
#   c_p(A,B) = x_AB · g_p / sum_{q shared} g_q.
# A person's BLOCK = the cells among that person's articles (n_p(n_p-1)/2 cells, n_p >= 2); "block authors" = n_p >= 3.
# Pair attribution as in the seesaw reading (fit/community_link_readings.pair_blocks): tie (A,B) is attributed to the
# unordered dimension pair {k,l} with a_kl = P_Ak P_Bl + P_Al P_Bk (k != l) and to dimension k with P_Ak P_Bk, P = the
# fit's weighted memberships (ticket 100), aligned numbering. Data tie weight of the pair D_kl = sum_t x_t a_kl(t) splits
# over persons exactly. Reconstructed weight on the tie cells R_ties = sum_t xhat_t a_kl(t) (split over persons by the
# same fractions); the empty-cell part R_empty = R_kl(Omega) - R_ties.
# Checks: (i) P5 recomputed from P1's byline pattern equals the saved P5; (ii) D_kl / total equals the stored
# data_pair_share and R_kl(Omega) / D_kl the stored beta of fit/results/stage2/community_link_readings.json.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.author_blocks --out fit/results/stage2/author_blocks
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, json
from collections import defaultdict
import numpy as np
import scipy.sparse as sp

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
TOP = 10


def build_decomposition():
    """Upper-triangle tie cells (A < B) of P5, their saved values, and the person × cell fraction matrix F (columns sum
    to 1) with F[p, t] = g_p / sum_{q shared} g_q."""
    from . import data as D
    B = D.Build()
    P1 = B.load("P1_author_article").tocsr()
    P5 = sp.triu(B.load("P5_article_article"), 1).tocoo()
    n_p = np.diff(P1.indptr)
    g = np.where(n_p >= 2, 1.0 / np.maximum(n_p - 1, 1), 0.0)
    by_art = P1.tocsc()
    S = [set(by_art.indices[by_art.indptr[a]:by_art.indptr[a + 1]]) for a in range(P1.shape[1])]
    rows, cols, vals = [], [], []
    w = np.zeros(P5.nnz)
    for t, (a, b) in enumerate(zip(P5.row, P5.col)):
        sh = sorted(S[a] & S[b])
        assert sh, "tie without a shared person"
        gs = g[sh]; tot = gs.sum()
        rows += sh; cols += [t] * len(sh); vals += list(gs / tot)
        w[t] = tot / len(S[a] | S[b])
    F = sp.csr_matrix((vals, (rows, cols)), shape=(P1.shape[0], P5.nnz))
    # check (i): rebuild the saved values from the byline pattern
    s = np.zeros(P1.shape[1])
    np.add.at(s, P5.row, w * w); np.add.at(s, P5.col, w * w)
    s = np.sqrt(s)
    v = w / (s[P5.row] * s[P5.col]) ** 0.25
    err = float(np.max(np.abs(v - P5.data) / P5.data))
    return dict(A=P5.row.astype(np.int64), B=P5.col.astype(np.int64), x=P5.data.astype(float), F=F, n_p=n_p,
                check_rebuild_max_rel_err=err)


def concentration(contrib):
    """contrib: per-person non-negative amounts. Effective number 1 / sum share^2, persons carrying half, top-10 share."""
    c = contrib[contrib > 0]
    if c.sum() <= 0:
        return {"persons": 0, "n_eff": 0.0, "persons_for_half": 0, "top10_share": 0.0}
    s = np.sort(c)[::-1] / c.sum()
    return {"persons": int(len(c)), "n_eff": float(1 / (s ** 2).sum()),
            "persons_for_half": int(np.searchsorted(np.cumsum(s), 0.5) + 1), "top10_share": float(s[:TOP].sum())}


def data_summary(dec):
    n_p, F, x = dec["n_p"], dec["F"], dec["x"]
    W = F @ x                                    # person's co-authorship tie weight (saved scale)
    blk = n_p >= 3
    cells_in_block = np.asarray((F[blk] > 0).sum(0)).ravel() > 0
    out = {"persons": int(len(n_p)), "persons_by_articles": {str(k): int((n_p == k).sum()) for k in range(1, 6)},
           "persons_6plus": int((n_p >= 6).sum()), "persons_3plus": int(blk.sum()), "max_articles": int(n_p.max()),
           "articles_3plus_q50_q90": [float(np.percentile(n_p[blk], q)) for q in (50, 90)],
           "tie_cells": int(len(x)), "tie_cells_touching_a_block": int(cells_in_block.sum()),
           "share_weight_from_3plus": float(W[blk].sum() / W.sum()),
           "share_weight_from_2": float(W[n_p == 2].sum() / W.sum()),
           "share_weight_from_6plus": float(W[n_p >= 6].sum() / W.sum()),
           "concentration_all": concentration(W)}
    return out


def per_fit(d, dec, group):
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    from .stage2_closure import recon_kk, xhat
    f = load_fit(d)
    if not f["result"]["converged"]:
        return None
    rds = _rds_of(f["job"]); U, Z = load_UZ(d)
    rel = {x: tuple(v) for x, v in f["result"]["relations"].items()}
    rd = next(r for r in rds if r.name == "article_article")
    P = M.weighted_memberships(U, Z, rel)["article"]["P"]
    # the fit's tie values on the upper triangle, in the decomposition's cell order
    up = rd.tie_row < rd.tie_col
    key = {(a, b): v for a, b, v in zip(rd.tie_row[up], rd.tie_col[up], rd.tie_val[up])}
    x = np.array([key[(a, b)] for a, b in zip(dec["A"], dec["B"])])
    scale = float(np.median(x / dec["x"]))
    xh = xhat(U, Z, rd, dec["A"], dec["B"])
    R_omega = recon_kk(U, Z, rd, P, P)
    PA, PB = P[dec["A"]], P[dec["B"]]
    F, n_p = dec["F"], dec["n_p"]
    blk = n_p >= 3
    total = x.sum()
    out = {"group": group, "seed": f["job"]["seed"], "scale": scale, "pairs": {}}
    for k, l in PAIRS + [(k, k) for k in range(P.shape[1])]:
        a = PA[:, k] * PB[:, l] + (PA[:, l] * PB[:, k] if k != l else 0.0)
        Dp = F @ (x * a); Rp = F @ (xh * a)
        D_, Rt = float(Dp.sum()), float(Rp.sum())
        Ro = float(R_omega[k, l] + R_omega[l, k]) if k != l else float(R_omega[k, k])
        Ro_half = Ro / 2.0       # R_omega counts both triangles of the symmetric relation; D, Rt are upper-triangle sums
        top = np.argsort(Dp)[::-1][:TOP]
        rest = np.setdiff1d(np.nonzero(Dp > 0)[0], top)
        out["pairs"][f"{k}{l}"] = {
            "data_share": D_ / total, "data_weight": D_,
            "share_from_3plus": float(Dp[blk].sum() / D_), "share_from_2": float(Dp[n_p == 2].sum() / D_),
            "concentration": concentration(Dp),
            "beta_omega": Ro_half / D_, "beta_tie_cells": Rt / D_, "empty_part": (Ro_half - Rt) / D_,
            "beta_tie_cells_top10_persons": float(Rp[top].sum() / Dp[top].sum()),
            "beta_tie_cells_other_persons": float(Rp[rest].sum() / Dp[rest].sum()) if len(rest) else None,
            "top10_share_of_tie_cell_shortfall": float((Dp[top] - Rp[top]).sum() / (D_ - Rt)) if D_ > Rt else None,
        }
    return out


def _mq(v):
    v = np.array([x for x in v if x is not None], float)
    return {"median": float(np.median(v)), "q05": float(np.percentile(v, 5)), "q95": float(np.percentile(v, 95)), "n": int(len(v))}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    from .stage2_readings import stage2_cells
    dec = build_decomposition()
    print("check (i) P5 rebuilt from bylines, max relative error", dec["check_rebuild_max_rel_err"], flush=True)
    DS = data_summary(dec)
    dirs = [(d, t[3]) for t in stage2_cells() if t[0] == 2 and t[1] == 4 for d in t[4]]
    rows = [r for r in (per_fit(d, dec, g) for d, g in dirs) if r is not None]
    # check (ii) against the stored seesaw readings
    ref = json.load(open("fit/results/stage2/community_link_readings.json"))["units"]
    refrows = {(u["group"], x["seed"]): x["seesaw"]["article_article"] for u in ref if u["approach"] == 2 for x in u["rows"]}
    e_sh = e_b = 0.0; nchk = 0
    for r in rows:
        x = refrows.get((r["group"], r["seed"]))
        if x is None:
            continue
        nchk += 1
        for k, l in PAIRS:
            e_sh = max(e_sh, abs(r["pairs"][f"{k}{l}"]["data_share"] - x["data_pair_share"][k][l]))
            b = x["beta"][k][l]
            if b is not None and np.isfinite(b):
                e_b = max(e_b, abs(r["pairs"][f"{k}{l}"]["beta_omega"] - b))
    print(f"check (ii) {nchk} fits: max |data share - stored| {e_sh:.2e}, max |beta - stored| {e_b:.2e}", flush=True)
    keys = list(rows[0]["pairs"])
    summ = {}
    for k in keys:
        P = [r["pairs"][k] for r in rows]
        summ[k] = {m: _mq([p[m] for p in P]) for m in ("data_share", "share_from_3plus", "share_from_2", "beta_omega",
                                                         "beta_tie_cells", "empty_part", "beta_tie_cells_top10_persons",
                                                         "beta_tie_cells_other_persons", "top10_share_of_tie_cell_shortfall")}
        for m in ("n_eff", "persons_for_half", "top10_share", "persons"):
            summ[k][m] = _mq([p["concentration"][m] for p in P])
    R = {"data": DS, "fits": len(rows), "checks": {"rebuild_max_rel_err": dec["check_rebuild_max_rel_err"],
         "fits_checked": nchk, "max_abs_err_data_share": e_sh, "max_abs_err_beta": e_b}, "summary": summ, "per_fit": rows}
    json.dump(R, open(a.out + ".json", "w"), indent=1, default=float)
    with open(a.out + ".log", "w") as fh:
        fh.write(json.dumps({"data": DS, "checks": R["checks"]}, indent=1, default=float) + "\n")
        for k in keys:
            s = summ[k]
            fh.write(f"{k}: share {s['data_share']['median']:.4f} | from 3+ {s['share_from_3plus']['median']:.3f} "
                     f"[{s['share_from_3plus']['q05']:.3f}, {s['share_from_3plus']['q95']:.3f}] | n_eff {s['n_eff']['median']:.1f} "
                     f"| half by {s['persons_for_half']['median']:.0f} | top10 {s['top10_share']['median']:.3f} | beta {s['beta_omega']['median']:.3f} "
                     f"= ties {s['beta_tie_cells']['median']:.3f} + empty {s['empty_part']['median']:.3f} | ties top10 "
                     f"{s['beta_tie_cells_top10_persons']['median']:.3f} vs others {s['beta_tie_cells_other_persons']['median']:.3f} "
                     f"| top10 share of tie-cell shortfall {s['top10_share_of_tie_cell_shortfall']['median']:.3f}\n")
    print(open(a.out + ".log").read())


if __name__ == "__main__":
    main()
