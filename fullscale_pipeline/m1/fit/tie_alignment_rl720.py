"""RL-720: tie alignment within and between communities, all five relational matrices of approach 1, both facets of each
(owner 2026-12-20: "I think now if we have settled everything on the allignment test you can construct and run it"; design
RL-716 (soft measures only, no threshold subgroups), RL-717 (within-community share; homophily per tie and pooled),
RL-718 (expected and adjusted within-community shares approved), RL-719 (Jensen-Shannon similarity; name "alter
membership homophily, pooled alters"; "bridging potential" not used as a term)).
Fit: approach 1 seed 97 (dominant mode); memberships p = weighted memberships (ticket 100). Tie values x = the values the
fit saw (fold weights, Frobenius scaling; the final refit has no hidden cells). Descriptive only: no significance test.
  1  Contingency table per relational matrix X_r (rows facet f, columns facet g):
         M_r[k,l] = sum over ties (i,j) of x_ij p_i(k) q_j(l)
     = the tie value of X_r attributed to the community pair (k on the f side, l on the g side). Reconstructed table: the same
     with x replaced by the fitted values over all loss cells (observed rows x all columns): (P_f' U_f) Z_r (U_g' P_g).
     f side of community k (row k): within-community share = M[k,k] / row total k; criterion (a) diagonal cell larger than
     every other cell of the row (margin = (M[k,k] - largest other cell) / row total); criterion (b) within share > 0.5;
     expected within share = column total k / grand total (independence expected count / row total); adjusted = (within -
     expected) / (1 - expected). g side: the same on columns. Tie alignment A_r = trace / grand total.
     95 % intervals: 2,000 resamples of the described side's entities (each with all its ties in X_r).
     Yardstick: the same quantities in the other 94 dominant-mode fits and the 5 minor-mode fits (communities aligned to
     seed 97 by Hungarian matching on weighted columns, M.match, as for stability).
  2  Alter membership homophily (entity level), similarity s(p, q) = 1 - sqrt(JSD(p, q) / ln 2) (JSD natural log):
     per tie:        h_tie(i)  = sum_j x_ij s(p_i, q_j) / sum_j x_ij
     pooled alters:  h_pool(i) = s(p_i, a_i / |a_i|), a_i = sum_j x_ij q_j (tie-value-weighted alters' membership)
     Distributions by tie-count band; soft per-community means (sum_i p_i(k) h(i) / sum_i p_i(k)); medians by main community
     beside (label view). Relation to the membership distribution (continuous): Spearman correlation with the largest
     membership share, and partial Spearman controlling for the entity's number of ties in X_r; also with reproducibility
     across fits = mean over the 94 dominant-mode fits of s(p_i in seed 97, p_i in the aligned fit) and with stability H
     (share of those fits with the same main community; label view). 95 % intervals: 500 resamples of entities.
     Same-facet consistency across matrices: Spearman correlation of h_pool of one entity in two matrices.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/tie_alignment_rl720.py
  -> RDS _analysis/interactions_rl720/tie_alignment_rl720.{json,md} (+ fits/ cache); provisional figures
     fit/results/stage0/provisional_plots/interactions_rl720_{within,hist,htie,hpool}.png"""
import os, json, glob, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import warnings
import numpy as np
import scipy.sparse as sp
from scipy.stats import rankdata
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from fit import measures as M
from fit.aggregate import load_fit, load_UZ, _rds_of
assert os.environ.get("M1_ALIGNED") != "1"
warnings.filterwarnings("ignore", "invalid value encountered", RuntimeWarning)   # article×journal: every article has 1 tie (correlations with tie count undefined)
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "interactions_rl720/"
os.makedirs(O + "fits", exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; NBOOT = 2000; NBOOT_COR = 500
MINOR = {11, 31, 72, 79, 89}; LN2 = np.log(2.0); rng = np.random.default_rng(7201)
COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]
NAME = {"parent_child": "parent×child", "child_article": "child×article", "author_article": "author×article",
        "author_affiliation": "author×organisation", "article_journal": "article×journal"}
PL = {"parent": "parents", "child": "children", "article": "articles", "author": "authors", "organisation": "organisations",
      "journal": "journals"}
BANDS = M.TIE_BANDS
DATA_KEYS = ("journal_multiplier", "semantic_split", "drop", "use_journal", "binary", "log_damping", "mass_weights",
             "semantic_pull", "child_child", "journal_form", "journal_mass", "swap_p")

dirs, jobs = {}, {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d; jobs[j["seed"]] = j
assert len(dirs) == 100
dkey = lambda j: (j["group"], j.get("build"), json.dumps({k: (j.get("arm") or {}).get(k) for k in DATA_KEYS}, sort_keys=True))
assert len({dkey(j) for j in jobs.values()}) == 1 and jobs[SEED]["group"] is None     # one data set, no hidden cells
rds = _rds_of(jobs[SEED]); assert all(len(rd.hid_tie_row) == 0 and len(rd.hid_empty_row) == 0 for rd in rds)


def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, Z, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def sim(A, B):
    """1 - Jensen-Shannon distance (base-2 divergence, square root), row by row."""
    Mm = 0.5 * (A + B)
    kl = lambda P, Q: (P * (np.log(np.clip(P, 1e-300, None)) - np.log(np.clip(Q, 1e-300, None)))).sum(-1)
    return 1.0 - np.sqrt(np.clip((0.5 * kl(A, Mm) + 0.5 * kl(B, Mm)) / LN2, 0.0, 1.0))


XS = {rd.name: sp.csr_matrix((rd.tie_val, (rd.tie_row, rd.tie_col)), shape=rd.shape) for rd in rds}
SIDES = [(rd, s) for rd in rds for s in ("row", "col")]
facet = lambda rd, s: rd.row_facet if s == "row" else rd.col_facet
other = lambda rd, s: rd.col_facet if s == "row" else rd.row_facet
sid = lambda rd, s: f"{rd.name}|{facet(rd, s)}"


def side_data(rd, s, W):
    """Entities of the described side with >= 1 tie: their memberships p, alters' tie-value-weighted membership sums a,
    tie value totals, tie counts."""
    X = XS[rd.name] if s == "row" else XS[rd.name].T.tocsr()
    A = np.asarray(X @ W[other(rd, s)]["P"]); xt = np.asarray(X.sum(1)).ravel(); n = np.diff(X.indptr)
    e = np.nonzero(n > 0)[0]
    return e, W[facet(rd, s)]["P"][e], A[e], xt[e], n[e]


def stats(Mt):
    """Rows of Mt = communities of the described side. Within share, criteria (a)/(b), expected and adjusted shares."""
    tot = Mt.sum(); row = Mt.sum(1); col = Mt.sum(0); d = np.diag(Mt)
    off = Mt.copy(); np.fill_diagonal(off, -np.inf)
    w = d / row; e = col / tot
    return {"within": w, "expected": e, "adjusted": (w - e) / (1 - e), "margin_a": (d - off.max(1)) / row,
            "largest_other": off.argmax(1), "largest_other_share": off.max(1) / row, "row_share": row / tot,
            "alignment": float(d.sum() / tot)}


def homophily(rd, s, W):
    e, P, A, xt, n = side_data(rd, s, W)
    r, c, x = rd.tie_row, rd.tie_col, rd.tie_val
    st = sim(W[rd.row_facet]["P"][r], W[rd.col_facet]["P"][c])                  # per tie, symmetric
    me = r if s == "row" else c
    nn = W[facet(rd, s)]["P"].shape[0]
    htie = (np.bincount(me, weights=x * st, minlength=nn) / np.maximum(np.bincount(me, weights=x, minlength=nn), 1e-300))[e]
    hpool = sim(P, A / A.sum(1, keepdims=True))
    return e, P, A, xt, n, htie, hpool, float((x * st).sum() / x.sum())


def recon(rd, U, Z, W):
    o = rd.obs_row_mask
    return (W[rd.row_facet]["P"][o].T @ U[rd.row_facet][o]) @ Z[rd.name] @ (U[rd.col_facet].T @ W[rd.col_facet]["P"])


def fit_summary(seed, W, U, Z, perm=None):
    if perm is not None:                         # align communities to seed 97: columns of P, U and core matrices
        W = {f: {"P": v["P"][:, perm]} for f, v in W.items()}
        U = {f: u[:, perm] for f, u in U.items()}; Z = {r: z[np.ix_(perm, perm)] for r, z in Z.items()}
    out = {}
    for rd, s in SIDES:
        Mt = XS[rd.name]; Mo = W[rd.row_facet]["P"].T @ np.asarray(Mt @ W[rd.col_facet]["P"])
        Mr = recon(rd, U, Z, W)
        st = stats(Mo if s == "row" else Mo.T)
        dm = Mo / Mo.sum() - Mr / Mr.sum(); st["obs_minus_recon"] = dm if s == "row" else dm.T
        e, P, A, xt, n, htie, hpool, glob_tie = homophily(rd, s, W)
        out[sid(rd, s)] = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in st.items()}
        out[sid(rd, s)].update(htie_median=float(np.median(htie)), hpool_median=float(np.median(hpool)),
                               htie_mean=float(htie.mean()), hpool_mean=float(hpool.mean()), tie_weighted_htie=glob_tie)
    return out


t0 = time.time()
U0, Z0, W0 = wm(SEED)
FACETS = list(U0)
rep_sum = {f: np.zeros(len(W0[f]["P"])) for f in FACETS}; agree = {f: np.zeros(len(W0[f]["P"])) for f in FACETS}
others = {}
for s in sorted(set(dirs) - {SEED}):
    cf = O + f"fits/{s}.json"; cr = O + f"fits/{s}_rep.npz"
    if os.path.exists(cf) and (s in MINOR or os.path.exists(cr)) and "obs_minus_recon" in next(iter(json.load(open(cf)).values())):
        others[s] = json.load(open(cf))
        if s not in MINOR:
            z = np.load(cr)
            for f in FACETS: rep_sum[f] += z["rep_" + f]; agree[f] += z["agree_" + f]
        continue
    U2, Z2, W2 = wm(s); perm = M.match(W0, W2, FACETS)
    others[s] = fit_summary(s, W2, U2, Z2, perm); json.dump(others[s], open(cf, "w"))
    if os.path.exists(cr) and s not in MINOR:
        z = np.load(cr)
        for f in FACETS: rep_sum[f] += z["rep_" + f]; agree[f] += z["agree_" + f]
        continue
    if s not in MINOR:
        rp = {f: sim(W0[f]["P"], W2[f]["P"][:, perm]) for f in FACETS}
        ag = {f: (W0[f]["P"].argmax(1) == W2[f]["P"][:, perm].argmax(1)).astype(float) for f in FACETS}
        np.savez_compressed(cr, **{"rep_" + f: rp[f] for f in FACETS}, **{"agree_" + f: ag[f] for f in FACETS})
        for f in FACETS: rep_sum[f] += rp[f]; agree[f] += ag[f]
print(f"other fits done {time.time() - t0:.0f}s")
DOM = sorted(set(dirs) - MINOR - {SEED}); assert len(DOM) == 94
REP = {f: rep_sum[f] / 94 for f in FACETS}; HST = {f: agree[f] / 94 for f in FACETS}
Hold = np.load(RA + "openalex_rl694/stability.npz")
for f in ("article", "author"): assert np.allclose(HST[f], Hold[f]), f                # same rule as RL-694
np.savez_compressed(O + "entity_reproducibility.npz", **{"rep_" + f: REP[f] for f in FACETS}, **{"H_" + f: HST[f] for f in FACETS})


def spearman(a, b): return float(np.corrcoef(rankdata(a), rankdata(b))[0, 1])


def boot_cor(fun, n, nb=NBOOT_COR):
    v = [fun(rng.integers(0, n, n)) for _ in range(nb)]
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


res = {"seed": SEED, "n_dominant_other": 94, "minor": sorted(MINOR), "sides": {}}
H_by = {}
for rd, s in SIDES:
    f, g = facet(rd, s), other(rd, s); key = sid(rd, s)
    Mo = W0[rd.row_facet]["P"].T @ np.asarray(XS[rd.name] @ W0[rd.col_facet]["P"])
    Mr = recon(rd, U0, Z0, W0)
    Mt, Rt = (Mo, Mr) if s == "row" else (Mo.T, Mr.T)
    st = stats(Mt); sr = stats(Rt)
    e, P, A, xt, n, htie, hpool, glob_tie = homophily(rd, s, W0)
    # bootstrap over the described side's entities: M = P' A (rows = described side's communities)
    bt = {k: [] for k in ("within", "expected", "adjusted", "margin_a", "alignment")}
    for _ in range(NBOOT):
        w = np.bincount(rng.integers(0, len(e), len(e)), minlength=len(e)).astype(float)
        sb = stats((P * w[:, None]).T @ A)
        for k in bt: bt[k].append(sb[k])
    ci = {k: [np.percentile(np.array(v), 2.5, 0).tolist(), np.percentile(np.array(v), 97.5, 0).tolist()] for k, v in bt.items()}
    yd = {k: np.array([others[x][key][k] for x in DOM]) for k in ("within", "expected", "adjusted", "margin_a", "alignment", "obs_minus_recon",
                                                                 "htie_median", "hpool_median", "tie_weighted_htie")}
    ym = {k: np.array([others[x][key][k] for x in sorted(MINOR)]) for k in yd}
    yard = {k: [np.percentile(v, 2.5, 0).tolist(), np.percentile(v, 97.5, 0).tolist()] for k, v in yd.items()}
    minor = {k: v.tolist() for k, v in ym.items()}
    # entity level
    top = P.max(1); ent = M.entropy_bits(P); main = P.argmax(1); fi = e
    ent_pool = M.entropy_bits(A / A.sum(1, keepdims=True)); multi = n >= 2
    bands = {}
    for lo, hi, nm in BANDS:
        mk = (n >= lo) & (n <= hi)
        if mk.any():
            bands[nm] = {"entities": int(mk.sum()), "htie_median": float(np.median(htie[mk])), "hpool_median": float(np.median(hpool[mk])),
                         "htie_q": np.percentile(htie[mk], [10, 25, 75, 90]).tolist(), "hpool_q": np.percentile(hpool[mk], [10, 25, 75, 90]).tolist()}
    soft = {}
    for nm, h in (("htie", htie), ("hpool", hpool)):
        m = (P * h[:, None]).sum(0) / P.sum(0)
        b = []
        for _ in range(NBOOT):
            ix = rng.integers(0, len(e), len(e)); b.append((P[ix] * h[ix, None]).sum(0) / P[ix].sum(0))
        soft[nm] = {"mean": m.tolist(), "ci": [np.percentile(b, 2.5, 0).tolist(), np.percentile(b, 97.5, 0).tolist()],
                    "median_by_main": [float(np.median(h[main == k])) if (main == k).any() else None for k in range(K)],
                    "n_by_main": [int((main == k).sum()) for k in range(K)]}
    cors = {}
    rep, Hs = REP[f][fi], HST[f][fi]
    for nm, h in (("htie", htie), ("hpool", hpool)):
        cors[nm] = {
            "top": [spearman(h, top), boot_cor(lambda ix: spearman(h[ix], top[ix]), len(e))],
            "top_partial_ties": [M.partial_spearman(h, top, [n]), boot_cor(lambda ix: M.partial_spearman(h[ix], top[ix], [n[ix]]), len(e))],
            "entropy": spearman(h, ent),
            "ties": [spearman(h, n), boot_cor(lambda ix: spearman(h[ix], n[ix]), len(e))],
            "reproducibility": [spearman(h, rep), boot_cor(lambda ix: spearman(h[ix], rep[ix]), len(e))],
            "reproducibility_partial_ties": M.partial_spearman(h, rep, [n]),
            "stability_H": spearman(h, Hs)}
    cors["top_vs_ties"] = spearman(top, n); cors["rep_vs_ties"] = spearman(rep, n)
    res["sides"][key] = {
        "matrix": NAME[rd.name], "facet": f, "other_facet": g, "entities": int(len(e)), "ties": int(len(rd.tie_val)),
        "observed_table_share": (Mt / Mt.sum()).tolist(), "reconstructed_table_share": (Rt / Rt.sum()).tolist(),
        "reconstructed_total_over_observed": float(Rt.sum() / Mt.sum()),
        "observed": {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in st.items()},
        "reconstructed": {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in sr.items()},
        "ci": ci, "yardstick_dominant": yard, "minor_mode": minor,
        "htie_median": float(np.median(htie)), "hpool_median": float(np.median(hpool)), "htie_mean": float(htie.mean()),
        "hpool_mean": float(hpool.mean()), "tie_weighted_htie": glob_tie,
        "htie_q": np.percentile(htie, [10, 25, 75, 90]).tolist(), "hpool_q": np.percentile(hpool, [10, 25, 75, 90]).tolist(),
        "hpool_minus_htie_median": float(np.median(hpool - htie)), "share_hpool_ge_htie": float((hpool >= htie - 1e-12).mean()),
        "bands": bands, "soft_by_community": soft, "correlations": cors,
        "top_median": float(np.median(top)), "top_q": np.percentile(top, [10, 25, 75, 90]).tolist(), "rep_median": float(np.median(rep)),
        "share_top_ge_0.99": float((top >= 0.99).mean()),
        "entropy_ego_median_2plus": float(np.median(ent[multi])) if multi.any() else None,
        "entropy_pooled_alters_median_2plus": float(np.median(ent_pool[multi])) if multi.any() else None,
        "share_ego_more_concentrated_2plus": float((ent[multi] < ent_pool[multi]).mean()) if multi.any() else None,
        "entities_2plus": int(multi.sum())}
    np.savez_compressed(O + f"entity_{rd.name}_{f}.npz", idx=e, htie=htie, hpool=hpool, ties=n, value=xt, top=top, rep=rep, H=Hs, ent=ent, ent_pool=ent_pool)
    H_by[key] = (e, hpool, top)
    print(key, f"{time.time() - t0:.0f}s")

# same facet in two matrices: Spearman of pooled-alters homophily
cross = {}
for f in FACETS:
    ks = [k for k in H_by if k.split("|")[1] == f]
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            (e1, h1, t1), (e2, h2, t2) = H_by[ks[i]], H_by[ks[j]]
            com, i1, i2 = np.intersect1d(e1, e2, return_indices=True)
            a, b, t = h1[i1], h2[i2], t1[i1]                     # t = the entity's own largest membership share
            cross[f"{ks[i]} ~ {ks[j]}"] = {"entities": int(len(com)), "spearman": spearman(a, b),
                                          "ci": boot_cor(lambda ix: spearman(a[ix], b[ix]), len(com)),
                                          "partial_largest_share": M.partial_spearman(a, b, [t]),
                                          "partial_ci": boot_cor(lambda ix: M.partial_spearman(a[ix], b[ix], [t[ix]]), len(com))}
res["cross_matrix"] = cross
json.dump(res, open(O + "tie_alignment_rl720.json", "w"), indent=1)

# ------------------------------------------------------------------------------------------------------------ report
L = ["# RL-720 tie alignment (approach 1 seed 97)", ""]
f2 = lambda v: f"{v:.3f}"; pc = lambda v: f"{100 * v:.1f}"
for key, r in res["sides"].items():
    o, c, y, rr = r["observed"], r["ci"], r["yardstick_dominant"], r["reconstructed"]
    L += [f"## {r['matrix']}, {r['facet']} side ({r['entities']} {PL[r['facet']]} with ties; {r['ties']} ties)", "",
          f"A_r = {f2(o['alignment'])} [{f2(c['alignment'][0])}, {f2(c['alignment'][1])}], other fits {f2(y['alignment'][0])}–{f2(y['alignment'][1])}, "
          f"minor {', '.join(f2(v) for v in r['minor_mode']['alignment'])}; reconstructed {f2(rr['alignment'])}; recon total / observed {f2(r['reconstructed_total_over_observed'])}", "",
          "| k | share of tie value | within % [95 %] | other fits | expected % | adjusted [95 %] | margin (a) [95 %] | largest other | within % reconstructed |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k in range(K):
        L.append(f"| c{k} | {pc(o['row_share'][k])} | {pc(o['within'][k])} [{pc(c['within'][0][k])}, {pc(c['within'][1][k])}] | "
                 f"{pc(y['within'][0][k])}–{pc(y['within'][1][k])} | {pc(o['expected'][k])} | {f2(o['adjusted'][k])} [{f2(c['adjusted'][0][k])}, {f2(c['adjusted'][1][k])}] | "
                 f"{f2(o['margin_a'][k])} [{f2(c['margin_a'][0][k])}, {f2(c['margin_a'][1][k])}] | c{o['largest_other'][k]} {pc(o['largest_other_share'][k])} | {pc(rr['within'][k])} |")
    L += ["", "Observed table, % of total (rows = this side's communities):", ""]
    for k in range(K): L.append("    " + "  ".join(f"{100 * v:6.2f}" for v in r["observed_table_share"][k]))
    L += ["Observed − reconstructed, percentage points of total [other fits 2.5–97.5 %]:"]
    for k in range(K): L.append("    " + "  ".join(f"{100 * (a - b):+6.2f} [{100 * lo:+.2f}, {100 * hi:+.2f}]" for a, b, lo, hi in zip(
        r["observed_table_share"][k], r["reconstructed_table_share"][k], y["obs_minus_recon"][0][k], y["obs_minus_recon"][1][k])))
    L += ["", f"Homophily: per tie median {f2(r['htie_median'])} (q10–90 {f2(r['htie_q'][0])}–{f2(r['htie_q'][3])}), pooled median {f2(r['hpool_median'])} "
          f"(q10–90 {f2(r['hpool_q'][0])}–{f2(r['hpool_q'][3])}); tie-weighted per-tie {f2(r['tie_weighted_htie'])}; other fits medians per tie "
          f"{f2(y['htie_median'][0])}–{f2(y['htie_median'][1])}, pooled {f2(y['hpool_median'][0])}–{f2(y['hpool_median'][1])}; median(pooled − per tie) {f2(r['hpool_minus_htie_median'])}", ""]
    L += ["| band | entities | per tie median | pooled median |", "|---|---|---|---|"]
    for nm, b in r["bands"].items(): L.append(f"| {nm} | {b['entities']} | {f2(b['htie_median'])} | {f2(b['hpool_median'])} |")
    so = r["soft_by_community"]
    L += ["", "| k | per tie soft mean [95 %] | pooled soft mean [95 %] | median by main (n) per tie / pooled |", "|---|---|---|---|"]
    for k in range(K):
        L.append(f"| c{k} | {f2(so['htie']['mean'][k])} [{f2(so['htie']['ci'][0][k])}, {f2(so['htie']['ci'][1][k])}] | {f2(so['hpool']['mean'][k])} "
                 f"[{f2(so['hpool']['ci'][0][k])}, {f2(so['hpool']['ci'][1][k])}] | {so['htie']['median_by_main'][k]} / {so['hpool']['median_by_main'][k]} ({so['htie']['n_by_main'][k]}) |")
    cr = r["correlations"]
    L += ["", "| correlation (Spearman) | per tie [95 %] | pooled [95 %] |", "|---|---|---|"]
    for nm in ("top", "top_partial_ties", "ties", "reproducibility"):
        L.append(f"| {nm} | {f2(cr['htie'][nm][0])} [{f2(cr['htie'][nm][1][0])}, {f2(cr['htie'][nm][1][1])}] | {f2(cr['hpool'][nm][0])} [{f2(cr['hpool'][nm][1][0])}, {f2(cr['hpool'][nm][1][1])}] |")
    L.append(f"| entropy | {f2(cr['htie']['entropy'])} | {f2(cr['hpool']['entropy'])} |")
    L.append(f"| reproducibility, partial ties | {f2(cr['htie']['reproducibility_partial_ties'])} | {f2(cr['hpool']['reproducibility_partial_ties'])} |")
    L.append(f"| stability H | {f2(cr['htie']['stability_H'])} | {f2(cr['hpool']['stability_H'])} |")
    L += [f"| largest share ~ ties | {f2(cr['top_vs_ties'])} | |", f"| reproducibility ~ ties | {f2(cr['rep_vs_ties'])} | |", "",
          f"Largest share: median {f2(r['top_median'])}, q10–90 {f2(r['top_q'][0])}–{f2(r['top_q'][3])}, share >= 0.99 {pc(r['share_top_ge_0.99'])} %. "
          f"Entities with >= 2 ties ({r['entities_2plus']}): entropy (bits) median ego {r['entropy_ego_median_2plus']}, pooled alters "
          f"{r['entropy_pooled_alters_median_2plus']}; ego more concentrated than pooled alters: {r['share_ego_more_concentrated_2plus']}", ""]
L += ["## Same facet, two matrices: Spearman of pooled-alters homophily", ""]
for k, v in cross.items(): L.append(f"- {k}: {v['entities']} entities, {f2(v['spearman'])} [{f2(v['ci'][0])}, {f2(v['ci'][1])}]; "
                                     f"partial on own largest share {f2(v['partial_largest_share'])} [{f2(v['partial_ci'][0])}, {f2(v['partial_ci'][1])}]")
open(O + "tie_alignment_rl720.md", "w").write("\n".join(L) + "\n")

# ------------------------------------------------------------------------------------------------- provisional plots
fig, ax = plt.subplots(5, 2, figsize=(10, 15), sharey=True)
for i, (rd, s) in enumerate(SIDES):
    a = ax[i // 2, i % 2]; r = res["sides"][sid(rd, s)]; o, c, y = r["observed"], r["ci"], r["yardstick_dominant"]
    for k in range(K):
        a.add_patch(plt.Rectangle((k - 0.22, y["within"][0][k]), 0.44, max(y["within"][1][k] - y["within"][0][k], 0.004), color="0.85", lw=0))
        a.errorbar(k, o["within"][k], yerr=[[o["within"][k] - c["within"][0][k]], [c["within"][1][k] - o["within"][k]]], fmt="o", color=COL[k], ms=8, capsize=3)
        a.plot([k - 0.25, k + 0.25], [o["expected"][k]] * 2, color="k", lw=2)
        a.plot(k + 0.3, r["reconstructed"]["within"][k], marker="x", color="0.3", ms=6)
    a.axhline(0.5, ls="--", color="0.5", lw=1); a.set_xticks(range(K)); a.set_xticklabels([f"c{k}" for k in range(K)]); a.set_ylim(0, 1)
    a.set_title(f"{r['matrix']}: {r['facet']} side (A_r {o['alignment']:.2f})", fontsize=10)
    if i % 2 == 0: a.set_ylabel("within-community share")
fig.suptitle("Within-community share (dot, 95 % interval), other dominant-mode fits (grey), expected share (black bar),\nreconstructed (x); dashed = 0.5", fontsize=10)
fig.tight_layout(); fig.savefig(FIG + "interactions_rl720_within.png", dpi=110); plt.close(fig)

fig, ax = plt.subplots(5, 2, figsize=(10, 15))
for i, (rd, s) in enumerate(SIDES):
    a = ax[i // 2, i % 2]; z = np.load(O + f"entity_{rd.name}_{facet(rd, s)}.npz")
    bins = np.linspace(0, 1, 41)
    a.hist(z["htie"], bins, histtype="step", lw=2, color="#0072B2", label="per tie", density=True)
    a.hist(z["hpool"], bins, histtype="step", lw=2, color="#E69F00", label="pooled alters", density=True)
    a.set_title(f"{NAME[rd.name]}: {facet(rd, s)} side ({len(z['htie'])} entities)", fontsize=10); a.set_xlabel("alter membership homophily")
    if i == 0: a.legend(fontsize=8)
fig.tight_layout(); fig.savefig(FIG + "interactions_rl720_hist.png", dpi=110); plt.close(fig)

BC = ["#c6dbef", "#6baed6", "#2171b5", "#08306b"]
for nm, lab in (("htie", "per tie"), ("hpool", "pooled alters")):
    fig, ax = plt.subplots(5, 2, figsize=(10, 15), sharex=True, sharey=True)
    for i, (rd, s) in enumerate(SIDES):
        a = ax[i // 2, i % 2]; z = np.load(O + f"entity_{rd.name}_{facet(rd, s)}.npz")
        for bi, (lo, hi, bn) in enumerate(BANDS):
            mk = (z["ties"] >= lo) & (z["ties"] <= hi)
            if mk.sum() < 40: continue
            t, h = z["top"][mk], z[nm][mk]; q = np.quantile(t, np.linspace(0, 1, 11)); xs, ys = [], []
            for b in range(10):
                m2 = (t >= q[b]) & (t <= q[b + 1])
                if m2.sum() >= 10: xs.append(np.median(t[m2])); ys.append(np.median(h[m2]))
            a.plot(xs, ys, "-o", ms=3, color=BC[bi], label=f"{bn} ties (n={mk.sum()})")
        a.set_title(f"{NAME[rd.name]}: {facet(rd, s)} side", fontsize=10); a.legend(fontsize=7); a.set_ylim(0, 1)
        if i >= 8: a.set_xlabel("largest membership share")
        if i % 2 == 0: a.set_ylabel(f"homophily, {lab} (median)")
    fig.suptitle(f"Alter membership homophily, {lab}, against the largest membership share (medians within tenths of entities)", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG + f"interactions_rl720_{nm}.png", dpi=110); plt.close(fig)
print("done", f"{time.time() - t0:.0f}s")
