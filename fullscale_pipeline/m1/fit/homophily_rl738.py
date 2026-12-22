"""RL-738: alter membership homophily block (third interaction block), approach 1, all five relational matrices.
Owner decisions: RL-717/719 (two variants, per tie and pooled alters; similarity 1 - Jensen-Shannon distance), RL-721
(ranges over the 94 other dominant-mode fits, no resampling), RL-737 ("Main summary ... aggregate data by relational matrices
or by community if interesting disparities are found"; argmax breakdown dropped), RL-738 (tie-value-weighted per-matrix
summary approved; random-partner shuffle approved as a reference, "make sure that what by chance means is properly explained";
"you can compute entropy-based measure as well").
Memberships p = weighted memberships (ticket 100); tie values x = the values the fit saw. Descriptive only, no test.
  s(p, q) = 1 - sqrt(JSD(p, q) / ln 2)   (JSD with natural logarithms; 1 = identical memberships, 0 = no community in common)
  Entity i of facet f in relational matrix X_r, t_i = sum_j x_ij (its tie value in X_r):
    per tie        h_tie(i)  = sum_j x_ij s(p_i, q_j) / t_i
    pooled alters  h_pool(i) = s(p_i, abar_i), abar_i = sum_j x_ij q_j / t_i
  Per matrix (tie-value weighted):
    H_tie_r      = sum_i t_i h_tie(i) / sum_i t_i = sum over ties x_ij s(p_i, q_j) / sum x_ij   (same from both facets)
    H_pool_{r,f} = sum_i t_i h_pool(i) / sum_i t_i                                                (one per facet)
    the same two over entities with >= 2 ties only (with one tie, h_tie(i) = h_pool(i) exactly); share of their tie value
    with h_pool >= h_tie; share of the facet's tie value on entities with one tie.
  By community (soft): for community k of facet f, sum_i p_i(k) t_i h(i) / sum_i p_i(k) t_i.
  Entropy comparison (entities with >= 2 ties): tie-value-weighted mean entropy (bits) of the entity's own membership and of
    its partners' average membership abar_i; share of their tie value with own entropy < partners'-average entropy.
  Random-partner reference (reported fit only): in each matrix the partner end (column facet) of the tie list is permuted at
    random; each tie keeps its row entity and its tie value, every entity keeps its number of ties on both facets, memberships
    are unchanged; column-facet entities' tie-value totals change. NSHUF permutations; mean and 2.5-97.5 % over permutations.
    The reference answers: how similar would partners be if every entity kept its membership, its number of ties and its tie
    values but partners were selected at random, regardless of membership.
  Ranges: the same quantities in each of the 94 other dominant-mode fits (communities aligned to seed 97 by M.match) and the
    5 minor-mode fits; the shuffle is not repeated per fit.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/homophily_rl738.py
  -> RDS _analysis/homophily_rl738/{homophily_rl738.json, fits/} ; provisional figure
     fit/results/stage0/provisional_plots/homophily_rl738_distributions.png (not committed)."""
import os, json, glob, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from fit import measures as M
from fit.aggregate import load_fit, load_UZ, _rds_of

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "homophily_rl738/"
os.makedirs(O + "fits", exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/homophily_rl738_distributions.png"
SEED = 97; K = 4; NSHUF = 100; MINOR = {11, 31, 72, 79, 89}; LN2 = np.log(2.0); rng = np.random.default_rng(7381)
NAME = {"parent_child": "parent×child", "child_article": "child×article", "author_article": "author×article",
        "author_affiliation": "author×organisation", "article_journal": "article×journal"}
PL = {"parent": "parents", "child": "children", "article": "articles", "author": "authors", "organisation": "organisations",
      "journal": "journals"}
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


def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})


def sim(A, B):
    Mm = 0.5 * (A + B)
    kl = lambda P, Q: (P * (np.log(np.clip(P, 1e-300, None)) - np.log(np.clip(Q, 1e-300, None)))).sum(-1)
    return 1.0 - np.sqrt(np.clip((0.5 * kl(A, Mm) + 0.5 * kl(B, Mm)) / LN2, 0.0, 1.0))


def side(rd, s, Pr, Pc, r, c, x):
    """Entity values for the described facet (s = 'row' or 'col') given a tie list (r, c, x)."""
    me, Pm, Po, po_idx = (r, Pr, Pc, c) if s == "row" else (c, Pc, Pr, r)
    n_ent = Pm.shape[0]
    st = sim(Pr[r], Pc[c])
    t = np.bincount(me, weights=x, minlength=n_ent); n = np.bincount(me, minlength=n_ent)
    htie_num = np.bincount(me, weights=x * st, minlength=n_ent)
    A = np.zeros((n_ent, K))
    for k in range(K): A[:, k] = np.bincount(me, weights=x * Po[po_idx, k], minlength=n_ent)
    e = np.nonzero(n > 0)[0]
    t, n, P = t[e], n[e], Pm[e]; htie = htie_num[e] / t; abar = A[e] / t[:, None]
    return dict(e=e, t=t, n=n, P=P, htie=htie, hpool=sim(P, abar), ent=M.entropy_bits(P), ent_pool=M.entropy_bits(abar),
                H_tie=float((x * st).sum() / x.sum()))


def summarise(d):
    t, n, a, b = d["t"], d["n"], d["htie"], d["hpool"]; m = n >= 2
    w = lambda h, k: float((h[k] * t[k]).sum() / t[k].sum()) if k.any() else None
    allm = np.ones_like(m)
    out = {"H_tie": d["H_tie"], "H_tie_from_entities": w(a, allm), "H_pool": w(b, allm),
           "tie_value_share_one_tie": float(t[~m].sum() / t.sum()), "entity_share_one_tie": float((~m).mean()),
           "H_tie_2plus": w(a, m), "H_pool_2plus": w(b, m),
           "tie_value_share_pool_ge_tie_2plus": float(t[m & (b >= a - 1e-12)].sum() / t[m].sum()) if m.any() else None,
           "entropy_own_2plus": w(d["ent"], m), "entropy_partners_avg_2plus": w(d["ent_pool"], m),
           "tie_value_share_own_lower_2plus": float(t[m & (d["ent"] < d["ent_pool"])].sum() / t[m].sum()) if m.any() else None,
           "entities": int(len(t)), "entities_2plus": int(m.sum())}
    P = d["P"]
    for nm, h in (("tie", a), ("pool", b)):
        out["by_community_" + nm] = ((P * (t * h)[:, None]).sum(0) / (P * t[:, None]).sum(0)).tolist()
    out["community_tie_value_share"] = ((P * t[:, None]).sum(0) / t.sum()).tolist()
    return out


def fit_all(W):
    res = {}
    for rd in rds:
        Pr, Pc = W[rd.row_facet]["P"], W[rd.col_facet]["P"]
        for s in ("row", "col"):
            d = side(rd, s, Pr, Pc, rd.tie_row, rd.tie_col, rd.tie_val)
            res[f"{rd.name}|{rd.row_facet if s == 'row' else rd.col_facet}"] = (d, summarise(d))
    return res


t0 = time.time()
W0 = wm(SEED); FACETS = list(W0)
R0 = fit_all(W0)
# reproduce RL-720 (seed 97): entity values and tie-weighted per-tie similarity
old = json.load(open(RA + "interactions_rl720/tie_alignment_rl720.json"))["sides"]
for key, (d, sm) in R0.items():
    rd_name, f = key.split("|"); z = np.load(RA + f"interactions_rl720/entity_{rd_name}_{f}.npz")
    assert np.array_equal(z["idx"], d["e"]) and np.allclose(z["htie"], d["htie"]) and np.allclose(z["hpool"], d["hpool"])
    assert np.isclose(old[key]["tie_weighted_htie"], sm["H_tie"]) and np.isclose(sm["H_tie"], sm["H_tie_from_entities"])
print("seed 97 reproduces RL-720", f"{time.time() - t0:.0f}s")

# random-partner reference (reported fit)
shuf = {key: [] for key in R0}; dup = {}
for rd in rds:
    Pr, Pc = W0[rd.row_facet]["P"], W0[rd.col_facet]["P"]
    for b in range(NSHUF):
        c2 = rd.tie_col[rng.permutation(len(rd.tie_col))]
        if b == 0:
            pairs = rd.tie_row.astype(np.int64) * rd.shape[1] + c2
            dup[rd.name] = float(1 - len(np.unique(pairs)) / len(pairs))
        for s in ("row", "col"):
            d = side(rd, s, Pr, Pc, rd.tie_row, c2, rd.tie_val)
            assert np.array_equal(d["n"], R0[f"{rd.name}|{rd.row_facet if s == 'row' else rd.col_facet}"][0]["n"])
            shuf[f"{rd.name}|{rd.row_facet if s == 'row' else rd.col_facet}"].append(summarise(d))
print("shuffles done", f"{time.time() - t0:.0f}s")

# other fits
others = {}
for s_ in sorted(set(dirs) - {SEED}):
    cf = O + f"fits/{s_}.json"
    if os.path.exists(cf): others[s_] = json.load(open(cf)); continue
    W2 = wm(s_); perm = M.match(W0, W2, FACETS)
    W2 = {f: {"P": v["P"][:, perm]} for f, v in W2.items()}
    others[s_] = {k: sm for k, (d, sm) in fit_all(W2).items()}; json.dump(others[s_], open(cf, "w"))
print("other fits done", f"{time.time() - t0:.0f}s")
DOM = sorted(set(dirs) - MINOR - {SEED}); assert len(DOM) == 94

SCAL = ("H_tie", "H_pool", "H_tie_2plus", "H_pool_2plus", "tie_value_share_pool_ge_tie_2plus", "entropy_own_2plus",
        "entropy_partners_avg_2plus", "tie_value_share_own_lower_2plus")
VEC = ("by_community_tie", "by_community_pool", "community_tie_value_share")
out = {"seed": SEED, "n_shuffles": NSHUF, "duplicate_pair_share_first_shuffle": dup, "sides": {}}
for key, (d, sm) in R0.items():
    rd_name, f = key.split("|")
    rng_ = {}
    for k in SCAL + VEC:
        if sm[k] is None: continue
        v = np.array([others[x][key][k] for x in DOM], dtype=float)
        rng_[k] = {"p2.5": np.percentile(v, 2.5, 0).tolist(), "p97.5": np.percentile(v, 97.5, 0).tolist(),
                   "min": v.min(0).tolist(), "max": v.max(0).tolist(),
                   "minor": [others[x][key][k] for x in sorted(MINOR)]}
    ref = {}
    for k in SCAL + VEC[:2]:
        if sm[k] is None: continue
        v = np.array([z[k] for z in shuf[key]], dtype=float)
        ref[k] = {"mean": v.mean(0).tolist(), "p2.5": np.percentile(v, 2.5, 0).tolist(), "p97.5": np.percentile(v, 97.5, 0).tolist()}
    out["sides"][key] = {"matrix": NAME[rd_name], "facet": f, "reported": sm, "range_over_fits": rng_, "random_partner_reference": ref}
json.dump(out, open(O + "homophily_rl738.json", "w"), indent=1)

# figure: tie-value-weighted distributions of the two variants, per facet of each matrix (reported fit)
fig, axes = plt.subplots(2, 5, figsize=(17, 6.4)); bins = np.linspace(0, 1, 26)
for i, rd in enumerate(rds):
    for j, f in enumerate((rd.row_facet, rd.col_facet)):
        a = axes[j, i]; d = R0[f"{rd.name}|{f}"][0]; w = d["t"] / d["t"].sum() * 100
        a.hist(d["htie"], bins=bins, weights=w, color="#0072B2", alpha=0.55, label="per tie")
        if rd.name != "article_journal" or f != "article":
            a.hist(d["hpool"], bins=bins, weights=w, histtype="step", lw=2, color="#D55E00", label="pooled alters")
        a.set_title(f"{NAME[rd.name]}: {PL[f]}", fontsize=10); a.set_xlim(0, 1)
        if i == 0: a.set_ylabel("% of the facet's tie value")
        if j == 1: a.set_xlabel("similarity with partners")
axes[0, 0].legend(fontsize=8, loc="upper left")
fig.suptitle("Alter membership homophily per entity, weighted by the entity's tie value in the matrix (reported fit, seed 97)", fontsize=11)
fig.tight_layout(); fig.savefig(FIG, dpi=130)
for key, v in out["sides"].items():
    r = v["reported"]; ref = v["random_partner_reference"]
    print(key, {k: round(r[k], 3) for k in ("H_tie", "H_pool")}, "ref", round(ref["H_tie"]["mean"], 3), round(ref["H_pool"]["mean"], 3))
print("duplicates", dup, f"{time.time() - t0:.0f}s")
