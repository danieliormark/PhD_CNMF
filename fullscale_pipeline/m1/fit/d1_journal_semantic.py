# Journals and semantic prediction at the lower semantic share (owner 2026-11-28: "do step 1 and prepare step 2 as a
# job"; RL-437). Question: at semantic share 0.65, binary journals recover part of the semantic held-out gain lost by
# lowering the share (approach 2: 60 → 74 % of the main-weighting no-journal gain at K 5). Where does that help come from?
# Arms (stage 1, study A): no journal matrix / binary journal matrix × main weighting (W1) / semantic share 0.65
# (codes J1, J2, J1_s065, J2_s065); candidate K 5, 8, 13; both approaches; 10 hold-out groups × 5 seeds.
#   relations (step 1, saved measures only): semantic held-out gain (within-class AP − degree-only reference with tie
#       weights) per semantic relation, child×article and child×parent, per arm; journal effect = binary − none at each
#       weighting, paired by group (mean over seeds), mean ± SE over groups, and as % of the no-journal main-weighting gain.
#   subsets (step 2, recomputed from saved factors; CSF job `fit/slurm/d1_journal_semantic.sh`): the same gain for
#       child×article hidden ties split by the article's journal — (a) the two journals whose articles formed the
#       journal-shaped communities at K 20 (Frontiers in Psychology, Scientific Reports), (b) journals with ≥ 50 trial
#       articles, (c) all other articles — within-class AP restricted to the subset's hidden ties and sampled empty cells
#       (same classes and empty-cell scale as the decided score); "all" = every article, which reproduces the per-fit child×article gain. Reading: if journals help mainly in (a)/(b), the help
#       is journals standing in for topics of large, broad journals.
# Usage (from fullscale_pipeline/m1, PYTHONPATH=.):
#   python -m fit.d1_journal_semantic relations --out fit/results/stage1/d1_journal_semantic_relations.json
#   python -m fit.d1_journal_semantic subsets --out fit/results/stage1/d1_journal_semantic_subsets.json --workers 16
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from collections import defaultdict
import numpy as np

from . import d1_analysis as A

ARMS = ("J1", "J2", "J1_s065", "J2_s065")
KS = (5, 8, 13)
SEM = ("child_article", "parent_child")
LARGE_NAMED = ("101550902", "101563288")            # NLM IDs: Frontiers in Psychology, Scientific Reports
LARGE_MIN = 50
CONTRASTS = (("J2", "J1", "binary − none, main weighting"), ("J2_s065", "J1_s065", "binary − none, semantic share 0.65"),
             ("J1_s065", "J1", "0.65 − main, no journals"), ("J2_s065", "J2", "0.65 − main, binary journals"))


def _label(f):
    a = A._arm_of(f)
    return a if a in ARMS else None


def summarise(rows, keys):
    """rows: per fit {approach, K, group, arm, <keys>}. Per approach, K and key: arm means (as % of J1's) and the
    contrasts, paired by group, mean ± SE over groups (also as % of J1's mean)."""
    by = defaultdict(list)
    for r in rows:
        by[(r["approach"], r["K"], r["arm"], r["group"])].append(r)
    out = {}
    for ap in (1, 2):
        for K in KS:
            e = {}
            for k in keys:
                gm = {arm: {g: np.mean([x[k] for x in by[(ap, K, arm, g)] if x.get(k) is not None])
                            for (a_, K_, arm_, g) in list(by) if (a_, K_, arm_) == (ap, K, arm)} for arm in ARMS}
                gm = {arm: {g: v for g, v in d.items() if v == v} for arm, d in gm.items()}
                if not gm.get("J1"):
                    continue
                base = float(np.mean(list(gm["J1"].values())))
                c = {"J1_mean": base, "arms_pct_of_J1": {arm: 100 * float(np.mean(list(d.values()))) / base for arm, d in gm.items() if d}}
                for x, y, name in CONTRASTS:
                    gs = sorted(set(gm.get(x, {})) & set(gm.get(y, {})))
                    v = np.array([gm[x][g] - gm[y][g] for g in gs])
                    if len(v) > 1:
                        c[name] = {"diff": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))),
                                   "pct_of_J1": 100 * float(v.mean()) / base, "se_pct": 100 * float(v.std(ddof=1) / math.sqrt(len(v))) / base}
                e[k] = c
            out[f"approach {ap} | K {K}"] = e
    return out


# ------------------------------------------------------------------------------------------- step 1: by relation
def run_relations(root, stage):
    units, _ = A.collect(root, stage, label=_label, Ks=KS)
    rows = []
    for (ap, K, g), arms in units.items():
        for arm, fs in arms.items():
            for f in fs:
                tp = f["measures"].get("heldout_two_part") or {}
                r = {"approach": ap, "K": K, "group": g, "arm": arm, "seed": f["job"]["seed"]}
                for rel in SEM:
                    v = tp.get(rel)
                    r[rel] = (v["ap_within_class"] - v["baseline_weights_ap_within_class"]) if v and v.get("ap_within_class") is not None else None
                rows.append(r)
    return {"summary": summarise(rows, SEM), "fits": len(rows)}


# --------------------------------------------------------------------------------------- step 2: by article subset
_G = {}


def _subset_fit(f):
    from . import measures as M
    from .aggregate import load_UZ, _rds_of
    U, Z = load_UZ(f["dir"]); rd = {r.name: r for r in _rds_of(f["job"])}["child_article"]
    jour, large_named, large_min = _G["jour"], _G["named"], _G["min"]
    Arow, B, Zr = U[rd.row_facet], U[rd.col_facet], Z[rd.name]
    assert rd.row_facet == "article"
    ht = ((Arow[rd.hid_tie_row] @ Zr) * B[rd.hid_tie_col]).sum(1)
    he = ((Arow[rd.hid_empty_row] @ Zr) * B[rd.hid_empty_col]).sum(1)
    n_empty_obs = int(rd.obs_row_mask.sum()) * rd.shape[1] - len(rd.tie_row) - len(rd.hid_tie_row)
    scale = math.floor(0.10 * n_empty_obs) / len(he)
    sr = np.bincount(rd.tie_row, weights=rd.tie_val, minlength=rd.shape[0]); sc = np.bincount(rd.tie_col, weights=rd.tie_val, minlength=rd.shape[1])
    wt, we = sr[rd.hid_tie_row] * sc[rd.hid_tie_col], sr[rd.hid_empty_row] * sc[rd.hid_empty_col]
    out = {}
    for name, sel in (("all", np.ones(len(jour), bool)), ("named_two", large_named), ("large_ge50", large_min), ("other", ~large_min)):
        kt, ke = sel[rd.hid_tie_row], sel[rd.hid_empty_row]
        ap = M.within_class_ap(ht, he, rd, scale, kt, ke)[0]; ref = M.within_class_ap(wt, we, rd, scale, kt, ke)[0]
        out[name] = (ap - ref) if ap is not None and ref is not None else None
        out[f"{name}_hidden_ties"] = int(kt.sum())
    j = f["job"]
    return {"approach": j["approach"], "K": j["K"], "group": j["group"], "seed": j["seed"], "arm": A._arm_of(f), **out}


def run_subsets(root, stage, workers, build=None):
    from . import data as D
    b = D.Build(build or D.BUILD); r, c, _ = b.ties("article_journal")
    jour = -np.ones(b.sizes["article"], dtype=np.int64); jour[r] = c
    cnt = np.bincount(jour[jour >= 0], minlength=len(b.index["journals"]))
    named_idx = [b.index["journals"].index(x) for x in LARGE_NAMED]
    _G.update(jour=jour, named=np.isin(jour, named_idx), min=(jour >= 0) & (cnt[np.maximum(jour, 0)] >= LARGE_MIN))
    units, _ = A.collect(root, stage, label=_label, Ks=KS)
    fits = [f for arms in units.values() for fs in arms.values() for f in fs]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            rows = pool.map(_subset_fit, fits, chunksize=4)
    else:
        rows = list(map(_subset_fit, fits))
    large = [b.index["journals"][i] for i in np.nonzero(cnt >= LARGE_MIN)[0]]
    return {"subsets": {"named_two": list(LARGE_NAMED), "large_ge50_journals": large,
                        "articles": {"named_two": int(_G["named"].sum()), "large_ge50": int(_G["min"].sum()),
                                     "other": int((~_G["min"]).sum())}},
            "summary": summarise(rows, ("all", "named_two", "large_ge50", "other")), "fits": len(rows), "per_fit": rows}


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("relations", "subsets"):
        p = sub.add_parser(n); p.add_argument("--root", default=A.ROOT); p.add_argument("--stage", default="stage1")
        p.add_argument("--out", required=True); p.add_argument("--workers", type=int, default=1); p.add_argument("--build", default=None)
    a = ap.parse_args()
    rep = run_relations(a.root, a.stage) if a.cmd == "relations" else run_subsets(a.root, a.stage, a.workers, a.build)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(rep, open(a.out, "w"), indent=1, default=lambda x: x.tolist() if isinstance(x, np.ndarray) else float(x))
    for cell, e in rep["summary"].items():
        print("==", cell)
        for k, c in e.items():
            print(f"  {k:14s} J1 {c['J1_mean']:.4f} | arms % " + " ".join(f"{x} {v:.0f}" for x, v in c["arms_pct_of_J1"].items())
                  + " | " + " | ".join(f"{n}: {c[n]['pct_of_J1']:+.1f}±{c[n]['se_pct']:.1f}" for _, _, n in CONTRASTS if n in c))


if __name__ == "__main__":
    main()
