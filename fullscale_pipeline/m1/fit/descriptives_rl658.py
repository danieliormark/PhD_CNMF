# Descriptive statistics of the Psychology data set for the results section (owner 2026-12-15: order of work approved, RL-658).
# Read-only, no fits, no community of any fit is read. Approach 1's five relational matrices of the build psych_trial_v3.
#   entities per facet; articles per year (PubMed electronic publication year, else print year, else OpenAlex year: the one source that covers
#   all 2,136 articles; publication_dates.json lacks the 713 added later and agrees on 1,392 of the other 1,423); per article: focal sentence units, parent and child
#   hyperedges, persons; density = ties ÷ observed cells (missing rows left out); degree = number of ties of an entity in one
#   relational matrix (entities in missing rows left out); hyperedge size = distinct non-number atoms; number of articles per
#   child / parent hyperedge. Outputs: counts only, no person names.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/descriptives_rl658.py fit/results/descriptives
import collections, csv, json, os, sys
import numpy as np, scipy.sparse as sp
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import chunk12v3 as B
from fit import data as D

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
b = D.BUILD_A; I = json.load(open(b + "index.json")); miss = json.load(open(b + "missing.json"))
q = lambda v: dict(n=int(len(v)), mean=float(np.mean(v)), sd=float(np.std(v, ddof=1)), min=float(np.min(v)), q25=float(np.percentile(v, 25)),
                   median=float(np.median(v)), q75=float(np.percentile(v, 75)), q95=float(np.percentile(v, 95)), max=float(np.max(v)),
                   share_one=float(np.mean(np.asarray(v) == 1)), zero=int(np.sum(np.asarray(v) == 0)))
R = {"entities": {f: len(I[D.FACET_INDEX[f]]) for f in D.FACETS}}
Y = {r["pmcid"]: r["year"] for r in csv.DictReader(open(B.CS + "subset_candidates_by_article.csv"))}
yr = collections.Counter(Y.get(a) or "unknown" for a in I["articles"]); assert "unknown" not in yr; R["articles_per_year"] = dict(sorted(yr.items()))

log = {}; recs = B.load_records(set(I["articles"])); units = B.semantic_units(recs, log)
ua = collections.Counter(u["pmcid"] for u in units); sent = {r["uid"]: r["sid"] for r in recs}
sa = collections.defaultdict(set); pa = collections.defaultdict(set); ca = collections.defaultdict(set); par_atoms = {}; par_nkid = {}; occ = collections.Counter()
for u in units:
    sa[u["pmcid"]].add(sent[u["uid"]])
    for pk, kids in u["parents"]:
        pa[pk].add(u["pmcid"]); occ[pk] += 1; par_atoms[pk] = frozenset().union(*kids); par_nkid[pk] = len(set(kids))
A = I["articles"]; CH = I["children"]
assert set(pa) == set(I["parents"]) and set(ua) == set(A)
R["sentence_units"] = len(units); R["sentences"] = sum(len(v) for v in sa.values())
R["per_article"] = {"sentences": q([len(sa[a]) for a in A])}
npa = collections.Counter(a for v in pa.values() for a in v); R["per_article"]["parent hyperedges"] = q([npa[a] for a in A])
csize = np.array([len(I["child_atoms"][c]) for c in CH])
focal = lambda s: any(a.endswith("/C/focal") for a in s)
cf = np.array([focal(I["child_atoms"][c]) for c in CH])

deg = {}; rel = {}
for r in D.APPROACH[1]:
    fn, rf, cf_, dom, _, mk, _ = D.RELATIONS[r]
    M = sp.load_npz(b + fn + ".npz").tocsr(); M.eliminate_zeros(); n, m = M.shape
    obs = np.ones(n, bool)
    if mk: obs[miss[mk]] = False
    dr, dc = np.diff(M.indptr), np.diff(M.tocsc().indptr)
    assert dr[~obs].sum() == 0
    deg[r] = {rf: dr[obs], cf_: dc}
    rel[r] = dict(domain=dom, rows=rf, columns=cf_, n_rows=n, n_cols=m, missing_rows=int((~obs).sum()), ties=int(M.nnz),
                  density=float(M.nnz / (obs.sum() * m)), degree={f: q(v) for f, v in deg[r].items()})
R["relations"] = rel
dfc = deg["child_article"]["child"]
band = [("1", csize == 1), ("2", csize == 2), ("3", csize == 3), ("4-5", (csize >= 4) & (csize <= 5)), ("6+", csize >= 6)]
R["child_size"] = {s: dict(n=int(k.sum()), share=float(k.mean()), with_focal=float(cf[k].mean()), in_one_article=float((dfc[k] == 1).mean()),
                           mean_articles=float(dfc[k].mean()), share_of_child_article_ties=float(dfc[k].sum() / dfc.sum())) for s, k in band}
P = I["parents"]; npar = np.array([len(pa[p]) for p in P])
R["parent"] = dict(atoms=q([len(par_atoms[p]) for p in P]), children=q([par_nkid[p] for p in P]), articles=q(npar), with_focal=float(np.mean([focal(par_atoms[p]) for p in P])))
R["child_size_all"] = q(csize)
json.dump(R, open(os.path.join(out, "descriptives.json"), "w"), indent=1)

# ---- figures
INK, MUTE, GRID, C = "#191919", "#666666", "#e6e6e6", ("#257de0", "#f47230")
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTE, "axes.labelcolor": INK, "text.color": INK, "xtick.color": MUTE, "ytick.color": MUTE,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .6})
ys = [y for y in sorted(yr) if y != "unknown"]
fig, ax = plt.subplots(figsize=(5, 2.9)); ax.bar(ys, [yr[y] for y in ys], width=.62, color=C[0])
for i, y in enumerate(ys): ax.text(i, yr[y] + 12, f"{yr[y]:,}", ha="center", color=INK)
ax.set_ylabel("Articles"); ax.set_xlabel("Publication year"); ax.tick_params(length=0); ax.set_yticks([])
ax.spines["left"].set_visible(False); fig.tight_layout(); fig.savefig(os.path.join(out, "articles_per_year.png"), dpi=200); plt.close(fig)
NAME = {"parent_child": "parent × child", "child_article": "child × article", "author_article": "author × article", "author_affiliation": "author × organisation", "article_journal": "article × journal"}
FN = {"parent": "parent hyperedges", "child": "child hyperedges", "article": "articles", "author": "authors", "organisation": "organisations", "journal": "journals"}
fig, axs = plt.subplots(2, 3, figsize=(9.2, 5.6), sharey=True)
for ax, r in zip(axs.flat, D.APPROACH[1]):
    for (f, v), c, ls in zip(deg[r].items(), C, ("-", (0, (5, 1.5)))):
        x = np.sort(v[v > 0]); ux, first = np.unique(x, return_index=True)
        ax.step(ux, 1 - first / len(x), where="pre", color=c, lw=2, ls=ls, label=FN[f])
        if len(ux) == 1: ax.plot(ux, [1], "o", ms=7, color=c)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_title(NAME[r], loc="left", fontsize=10); ax.grid(color=GRID, lw=.5); ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=8, loc="lower left", handlelength=2.4); ax.set_xlabel("Number of ties d"); ax.minorticks_off(); ax.set_xlim(left=.8)
for ax in axs[:, 0]: ax.set_ylabel("Share of entities with ≥ d ties")
axs.flat[5].axis("off"); fig.tight_layout(); fig.savefig(os.path.join(out, "degree_distributions.png"), dpi=200)
print(json.dumps(R, indent=None))
