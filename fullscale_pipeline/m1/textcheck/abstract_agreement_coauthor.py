"""[Extended 2026-12-03, owner: "yes, run the journal and organisation check" (RL-475): the same readings for pairs in the
same journal (article × journal) and pairs sharing an organisation (article × affiliation), each alone and all three
together ("any"); without those pairs, and partial given length + the indicator(s).]
Abstract agreement without co-authored pairs (owner 2026-12-03: "yes, run the comparison without co-author ties";
RL-474). Question: is approach 2's higher agreement between abstract similarity and co-membership (RL-473: +9–10 %) a
people effect — co-authors' abstracts resemble each other and approach 2 keeps co-authors together — or better idea
grouping?

Pairs: article pairs that share ≥ 1 person (an author in common in the author×article matrix, or a tie in the
article×article co-author matrix; all ties of the build, hidden ones included) are "co-authored"; all others are not.
Per approach, hold-out group and K (4, 5, 6): level = Spearman(text similarity, co-membership averaged over the group's
5 seeds) on the reading's covered articles (textcheck/abstract_similarity.py, unchanged definitions), computed on (a) all
pairs (reproduces RL-466), (b) pairs without a co-author link, (c) co-authored pairs only; plus (d) a partial Spearman
of text similarity with co-membership given pair size (text length), and (e) given the co-author indicator and pair
size (all pairs) — (d) vs (e) isolates the co-author indicator. Approach 2 − approach 1
paired by group, mean ± SE over 10 groups. Author IDs are used as matrix indices only; no names are read.
    python -m textcheck.abstract_agreement_coauthor --workers 10      (from fullscale_pipeline/m1, PYTHONPATH=.)
"""
import os
os.environ["M1_ALIGNED"] = "0"
import argparse, json, math
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from scipy.stats import rankdata
from textcheck.abstract_similarity import band, fit_memberships, partial, TS, HERE

BUILD = "/mnt/hum01-rds/Basov/p91688di/m1_chunk12v3/psych_trial_v3/"
KS = (4, 5, 6)
READ = (("whole", "plain"), ("whole", "masked"), ("focal", "plain"), ("focal", "masked"))


def coauthored():
    A = sp.load_npz(BUILD + "P1_author_article.npz").tocsc()
    A.data[:] = 1
    S = (A.T @ A).tocsr()
    C = sp.load_npz(BUILD + "P5_article_article.npz").tocsr()
    M = ((S + C + C.T) > 0).toarray()
    np.fill_diagonal(M, False)
    return M


def shared(fname):
    """Article pairs sharing ≥ 1 column entity of an article × entity build matrix (journal, organisation); indices only."""
    A = sp.load_npz(BUILD + fname).tocsr()
    A.data[:] = 1
    M = ((A @ A.T) > 0).toarray()
    np.fill_diagonal(M, False)
    return M


def unit(task):
    a, g, J, rmap = task
    from fit.measures import covered_entities
    CO = coauthored()
    JO, OR = shared("P4_article_journal.npz"), shared("P3_article_affiliation.npz")   # RL-475: same journal, shared organisation
    out = {"approach": a, "group": g, "levels": {}}
    F = {K: fit_memberships(a, g, K, J, rmap[K]) for K in KS}
    cov = {K: covered_entities([{"article": c} for _, _, c in F[K]], 0.5)["article"] for K in KS}
    for rd, v in READ:
        idx = np.load(TS + f"{rd}_articles.npy"); words = np.load(TS + f"{rd}_words.npy")
        X = sp.load_npz(TS + f"{rd}_{v}.npz"); T = (X @ X.T).toarray()
        for K in KS:
            sel = cov[K][idx]; ii = idx[sel]; n = len(ii); iu = np.triu_indices(n, 1)
            C = sum(P[ii] @ P[ii].T for _, P, _ in F[K]) / len(F[K])
            t, c = T[np.ix_(sel, sel)][iu], C[iu]
            co = CO[np.ix_(ii, ii)][iu]
            lw = np.log(np.maximum(words[sel], 1)); size = rankdata(lw[iu[0]] + lw[iu[1]])
            rho = lambda m: float(np.corrcoef(rankdata(t[m]), rankdata(c[m]))[0, 1])
            tr, cr = rankdata(t), rankdata(c)
            out["levels"][f"{rd}_{v}_K{K}"] = {"all": rho(np.ones(len(t), bool)), "without_coauthor": rho(~co),
                                               "coauthored_only": rho(co) if co.sum() > 10 else None,
                                               "partial_given_coauthor": partial(tr, cr, [co.astype(float), size]),
                                               "partial_given_size": partial(tr, cr, [size]),
                                               "pairs": int(len(t)), "coauthored_pairs": int(co.sum())}
            jo, orr = JO[np.ix_(ii, ii)][iu], OR[np.ix_(ii, ii)][iu]; anyl = co | jo | orr
            out["levels"][f"{rd}_{v}_K{K}"].update(
                without_journal=rho(~jo), without_organisation=rho(~orr), without_any=rho(~anyl),
                partial_given_journal=partial(tr, cr, [jo.astype(float), size]),
                partial_given_organisation=partial(tr, cr, [orr.astype(float), size]),
                partial_given_all_three=partial(tr, cr, [co.astype(float), jo.astype(float), orr.astype(float), size]),
                journal_pairs=int(jo.sum()), organisation_pairs=int(orr.sum()), any_pairs=int(anyl.sum()))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--out", default=HERE + "fit/results/stage2/abstract_agreement_coauthor.json")
    a = ap.parse_args()
    B = band()
    tasks = [(x, g, B[x]["J"], B[x]["r"]) for x in (1, 2) for g in range(10)]
    with Pool(a.workers) as p:
        units = []
        for u in p.imap_unordered(unit, tasks):
            units.append(u); print(f"  approach {u['approach']} group {u['group']} ({len(units)}/{len(tasks)})", flush=True)
    units.sort(key=lambda u: (u["approach"], u["group"]))
    summ = {}
    for key in units[0]["levels"]:
        for q in ("all", "without_coauthor", "coauthored_only", "partial_given_size", "partial_given_coauthor",
                  "without_journal", "without_organisation", "without_any", "partial_given_journal",
                  "partial_given_organisation", "partial_given_all_three"):
            g1 = {u["group"]: u["levels"][key][q] for u in units if u["approach"] == 1}
            g2 = {u["group"]: u["levels"][key][q] for u in units if u["approach"] == 2}
            if any(v is None for v in list(g1.values()) + list(g2.values())):
                continue
            d = np.array([g2[g] - g1[g] for g in g1])
            summ[f"{key}|{q}"] = {"approach_1": float(np.mean(list(g1.values()))), "approach_2": float(np.mean(list(g2.values()))),
                                  "diff": float(d.mean()), "se": float(d.std(ddof=1) / math.sqrt(len(d)))}
        summ[f"{key}|pairs"] = {q: float(np.mean([u["levels"][key][q] for u in units]))
                                for q in ("pairs", "coauthored_pairs", "journal_pairs", "organisation_pairs", "any_pairs")}
    json.dump({"summary": summ, "per_group": units}, open(a.out, "w"), indent=1)
    for k, v in summ.items():
        print(k, {q: round(x, 4) for q, x in v.items()})
    print("written", a.out)


if __name__ == "__main__":
    main()
