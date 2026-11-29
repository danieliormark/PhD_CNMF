# Quantitative assessment of journal-shaped communities (owner 2026-11-29: "I agree with your proposals"; RL-442).
# Saved stage-1 fits, hold-out group 1, seeds 1–5; settings with a journal matrix: binary journals (J2), idf journals (J4)
# at the main weighting, binary journals at semantic share 0.65 (J2_s065); K 5, 8, 13, 20; both approaches. Each fit's
# counterfactual = the no-journal fit of the same weighting, group and seed (J1, or J1_s065 for J2_s065).
# Per community k (articles: covered in the fit, with a journal; p_ik = weighted membership share):
#   class: journal-shaped (D1-M4: j_k ≥ 0.25 and p < 0.05 over 999 journal-label shuffles), journal-associated (p < 0.05,
#          j_k < 0.25), ordinary (a random sample of up to 3 per fit, as reference).
#   (a) concentration: j_k = share of k's article membership mass from its leading journal J (journals with ≥ 2
#       articles); lift = j_k ÷ J's share of the articles; among clear members (p_ik ≥ 0.5; 0.3 beside) the share from J.
#   (b) capture: share of J's own membership mass in k (Σ_{i∈J} p_ik ÷ n_J); share of J's articles with p_ik ≥ 0.5 (0.3).
#   (c) content check: among clear members, mean W-aware content similarity (cosine of x + x·W_rownorm, as
#       swap_link_measure) between J's members and the other members, against the other members among themselves:
#       gap = sim(J, others) − sim(others, others); yardstick: the J label reassigned at random among the clear members
#       (999 times; z and one-sided p for gap below the shuffles). Negative gap = J's members held in k by more than content.
#   (d) counterfactual: k matched to a community l of the no-journal fit (Hungarian on Jensen–Shannon distance between the
#       communities' article-membership profiles, i.e. columns of p normalised to sum 1); match quality = 1 − JS distance;
#       journal effect = j_k(J) − j_l(J), J = k's leading journal; robust to weak matches (added after the first test, match
#       quality 0.24–0.51): the largest j_l(J) over ALL communities l of the no-journal fit, and j_k(J) − that maximum.
#   (e) people check (added 2026-11-29, owner: "what about author-related similarity"): among clear members, the rate of
#       pairs sharing a person (approach 1: a common author; approach 2: a co-author tie) or an organisation between the
#       journal's members and the others − the others among themselves; journal-label shuffle z as in (c).
# Usage (from fullscale_pipeline/m1): PYTHONPATH=. python -m fit.d1_journal_community fit/results/stage1/d1_journal_community.json
import os
os.environ.setdefault("M1_ALIGNED", "0")
import json, sys
from collections import defaultdict
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import jensenshannon
sys.path.insert(0, ".")
from fit import d1_analysis as A, d1_extra as X

SETTINGS = {"J2": "J1", "J4": "J1", "J2_s065": "J1_s065"}
KS = (5, 8, 13, 20)
N_SH = 999
_G = {}


def _gram(f):
    from .swap_link_measure import _WN
    from .aggregate import _rds_of
    key = f["job"]["approach"]
    if key not in _G:
        ca = {r.name: r for r in _rds_of(f["job"])}["child_article"]
        Xm = sp.csr_matrix((np.ones(len(ca.tie_row)), (ca.tie_row, ca.tie_col)), shape=ca.shape)
        Xw = (Xm + Xm @ _WN).tocsr(); nw = np.sqrt(np.asarray(Xw.multiply(Xw).sum(1)).ravel())
        _G[key] = (Xw @ Xw.T).toarray() / np.maximum(np.outer(nw, nw), 1e-300)
    return _G[key]


def _people(f):
    """Article × article: share a person (approach 1: a common author; approach 2: a co-author tie — the same pairs) and
    share an organisation (approach 1: through their authors; approach 2: article×organisation). Dense booleans."""
    from .aggregate import _rds_of
    from .swap_link_measure import incidence
    key = ("people", f["job"]["approach"])
    if key not in _G:
        rds = {r.name: r for r in _rds_of(f["job"])}; n = rds["child_article"].shape[0]
        if f["job"]["approach"] == 1:
            Ea = incidence(rds["author_article"], n); A2 = rds["author_affiliation"]
            Eo = sp.csr_matrix((Ea @ sp.csr_matrix((np.ones(len(A2.tie_row)), (A2.tie_row, A2.tie_col)), shape=A2.shape)) > 0, dtype=float)
            Sp = (Ea @ Ea.T).toarray() > 0
        else:
            Eo = incidence(rds["article_affiliation"], n); T = incidence(rds["article_article"], n)
            Sp = (T + T.T).toarray() > 0
        So = (Eo @ Eo.T).toarray() > 0
        np.fill_diagonal(Sp, False); np.fill_diagonal(So, False)
        _G[key] = {"person": Sp, "organisation": So}
    return _G[key]


def _memberships(f):
    from . import measures as M
    from .aggregate import load_UZ, _rds_of
    U, Z = load_UZ(f["dir"]); rds = _rds_of(f["job"])
    wm = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
    return wm["article"]["P"], M.entity_coverage(U, Z, rds)["article"]


def _shares(P, lab, J):
    n = len(lab); colmass = np.maximum(P.sum(0), 1e-300)
    return np.asarray(sp.csr_matrix((np.ones(n), (lab, np.arange(n))), shape=(J, n)) @ P) / colmass


def one(task):
    (ap_, K, arm, seed), f, f0 = task
    from . import data as D
    b, jour = X._build_journal(f["job"].get("build") or D.BUILD)
    P, cov = _memberships(f); P0, cov0 = _memberships(f0)
    keep = (cov >= A.COVERAGE_C) & (cov0 >= A.COVERAGE_C) & (jour >= 0)
    arts = np.nonzero(keep)[0]; uj, lab = np.unique(jour[keep], return_inverse=True); J = len(uj)
    size = np.bincount(lab, minlength=J); ok = size >= 2; n = len(arts)
    Pk, P0k = P[arts], P0[arts]
    S = _shares(Pk, lab, J); Sm = np.where(ok[:, None], S, -1); jk, lead = Sm.max(0), Sm.argmax(0)
    rng = np.random.default_rng([ap_, K, seed, 107, len(arm)])
    ge = np.zeros(K)
    for _ in range(N_SH):
        ge += np.where(ok[:, None], _shares(Pk, rng.permutation(lab), J), -1).max(0) >= jk
    p = (1 + ge) / (1 + N_SH)
    cls = np.where((p < A.ALPHA) & (jk >= 0.25), "journal-shaped", np.where(p < A.ALPHA, "journal-associated", "ordinary"))
    ordinary = np.nonzero(cls == "ordinary")[0]
    pick = set(np.nonzero(cls != "ordinary")[0]) | set(rng.choice(ordinary, min(3, len(ordinary)), replace=False).tolist())
    # (d) matching of communities to the no-journal fit
    prof = lambda M_: M_ / np.maximum(M_.sum(0, keepdims=True), 1e-300)
    A1, A0 = prof(Pk), prof(P0k)
    cost = np.array([[jensenshannon(A1[:, k], A0[:, l]) for l in range(P0k.shape[1])] for k in range(K)])
    rows, cols = linear_sum_assignment(cost); match = dict(zip(rows, cols))
    S0 = _shares(P0k, lab, J)
    G = _gram(f)[np.ix_(arts, arts)]
    out = []
    for k in sorted(pick):
        Jl = lead[k]; inJ = lab == Jl; nJ = int(inJ.sum()); share_base = nJ / n
        r = {"approach": ap_, "K": K, "arm": arm, "seed": seed, "k": int(k), "class": str(cls[k]), "p": float(p[k]),
             "journal_nlm": b.index["journals"][uj[Jl]], "j_k": float(jk[k]), "lift": float(jk[k] / share_base),
             "journal_articles": nJ, "community_size": float(Pk[:, k].sum() / n)}
        for t in (0.5, 0.3):
            mem = Pk[:, k] >= t
            r[f"members_{t:g}"] = int(mem.sum())
            r[f"member_share_from_J_{t:g}"] = float((mem & inJ).sum() / mem.sum()) if mem.any() else None
            r[f"J_articles_share_ge_{t:g}"] = float((Pk[inJ, k] >= t).mean())
        r["capture_mass"] = float(Pk[inJ, k].sum() / nJ)
        # (c) content check among clear members (share ≥ 0.5)
        mem = np.nonzero(Pk[:, k] >= 0.5)[0]; mj = mem[inJ[mem]]; mo = mem[~inJ[mem]]
        if len(mj) >= 2 and len(mo) >= 3:
            def gap(jset, oset):
                Gjo = G[np.ix_(jset, oset)].mean()
                Goo = G[np.ix_(oset, oset)]; m = len(oset)
                return Gjo - (Goo.sum() - np.trace(Goo)) / (m * (m - 1)), Gjo, (Goo.sum() - np.trace(Goo)) / (m * (m - 1))
            g, sjo, soo = gap(mj, mo)
            null = []
            for _ in range(N_SH):
                perm = rng.permutation(mem); null.append(gap(perm[:len(mj)], perm[len(mj):])[0])
            null = np.array(null)
            r.update({"content_sim_J_others": float(sjo), "content_sim_others": float(soo), "content_gap": float(g),
                      "content_gap_null_mean": float(null.mean()), "content_gap_z": float((g - null.mean()) / max(null.std(), 1e-12)),
                      "content_gap_p_lower": float((1 + (null <= g).sum()) / (1 + N_SH))})
        # (e) people check (owner 2026-11-29: "what about author-related similarity"): among clear members, the rate of
        #     pairs sharing a person / an organisation between the journal's members and the others, against the others
        #     among themselves; yardstick: the journal label reassigned at random among the clear members (999 times)
        if len(mj) >= 2 and len(mo) >= 3:
            for name, Sx in _people(f).items():
                Sg = Sx[np.ix_(arts, arts)].astype(float)
                def pg(jset, oset, Sg=Sg):
                    m = len(oset); Soo = Sg[np.ix_(oset, oset)]
                    return Sg[np.ix_(jset, oset)].mean() - Soo.sum() / (m * (m - 1)), Sg[np.ix_(jset, oset)].mean(), Soo.sum() / (m * (m - 1))
                g, rjo, roo = pg(mj, mo); mjj = len(mj)
                rjj = Sg[np.ix_(mj, mj)].sum() / (mjj * (mjj - 1))
                null = []
                for _ in range(N_SH):
                    perm = rng.permutation(mem); null.append(pg(perm[:len(mj)], perm[len(mj):])[0])
                null = np.array(null)
                r.update({f"{name}_rate_J_others": float(rjo), f"{name}_rate_others": float(roo), f"{name}_rate_J_J": float(rjj),
                          f"{name}_gap": float(g), f"{name}_gap_z": float((g - null.mean()) / max(null.std(), 1e-12)),
                          f"{name}_gap_p_lower": float((1 + (null <= g).sum()) / (1 + N_SH))})
        l = match[k]
        r.update({"matched_quality": float(1 - cost[k, l]), "j_matched_same_journal": float(S0[Jl, l]),
                  "journal_effect": float(jk[k] - S0[Jl, l]),
                  "j_matched_leading": float(np.where(ok, S0[:, l], -1).max()),
                  # robust to weak matches: the largest share ANY community of the no-journal fit draws from J
                  "j_max_no_journal_same_journal": float(S0[Jl].max()), "journal_effect_vs_max": float(jk[k] - S0[Jl].max())})
        out.append(r)
    return out


def main(dst):
    fits = defaultdict(dict)
    arms = set(SETTINGS) | set(SETTINGS.values())
    units, _ = A.collect(A.ROOT, "stage1", label=lambda f: A._arm_of(f) if A._arm_of(f) in arms else None, Ks=KS, groups=[0])
    tasks = []
    for (ap_, K, g), byarm in units.items():
        for arm, ref in SETTINGS.items():
            ref_by_seed = {f["job"]["seed"]: f for f in byarm.get(ref, [])}
            for f in byarm.get(arm, []):
                if f["job"]["seed"] in ref_by_seed:
                    tasks.append(((ap_, K, arm, f["job"]["seed"]), f, ref_by_seed[f["job"]["seed"]]))
    tasks.sort(key=lambda t: t[0][0])
    with Pool(12) as Pl:
        res = Pl.map(one, tasks, chunksize=4)
    rows = [r for rs in res for r in rs]
    summ = defaultdict(lambda: defaultdict(list))
    for r in rows:
        summ[(r["approach"], r["K"], r["arm"], r["class"])]["_"].append(r)
    keys = ("j_k", "lift", "member_share_from_J_0.5", "J_articles_share_ge_0.5", "capture_mass", "content_gap",
            "content_gap_z", "matched_quality", "journal_effect", "j_matched_same_journal", "j_max_no_journal_same_journal",
            "journal_effect_vs_max", "person_rate_J_others", "person_rate_others", "person_rate_J_J", "person_gap_z",
            "organisation_rate_J_others", "organisation_rate_others", "organisation_rate_J_J", "organisation_gap_z")
    out = {"per_community": rows, "summary": {}}
    for (ap_, K, arm, c), d in sorted(summ.items()):
        rs = d["_"]
        e = {"communities": len(rs)}
        for k in keys:
            v = np.array([x[k] for x in rs if x.get(k) is not None], float)
            e[k] = [float(v.mean()), float(v.min()), float(v.max())] if len(v) else None
        e["content_gap_p_lower_below_0.05"] = int(sum(1 for x in rs if x.get("content_gap_p_lower", 1) < 0.05))
        e["content_checked"] = int(sum(1 for x in rs if "content_gap" in x))
        for nm in ("person", "organisation"):
            e[f"{nm}_gap_p_lower_below_0.05"] = int(sum(1 for x in rs if x.get(f"{nm}_gap_p_lower", 1) < 0.05))
        out["summary"][f"A{ap_} K{K} {arm} {c}"] = e
    json.dump(out, open(dst, "w"), indent=1)
    f = lambda v: "—" if v is None else f"{v[0]:+.3f} [{v[1]:+.3f}, {v[2]:+.3f}]"
    for name, e in out["summary"].items():
        print(f"{name:40s} n {e['communities']:3d} | j_k {f(e['j_k'])} lift {f(e['lift'])} | from J ≥0.5 {f(e['member_share_from_J_0.5'])}"
              f" | J≥0.5 {f(e['J_articles_share_ge_0.5'])} capture {f(e['capture_mass'])} | gap {f(e['content_gap'])} z {f(e['content_gap_z'])}"
              f" (p<.05 {e['content_gap_p_lower_below_0.05']}/{e['content_checked']}) | match {f(e['matched_quality'])} effect {f(e['journal_effect'])} | max j0 {f(e['j_max_no_journal_same_journal'])} effect vs max {f(e['journal_effect_vs_max'])}")


if __name__ == "__main__":
    main(sys.argv[1])
