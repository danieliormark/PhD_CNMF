# Stage-2 readings (i)–(iii) before the K choice (owner 2026-12-03: "Please run i ii and iii"; RL-469). Saved fits only;
# J* at each K's r* (B1); cells as fit/stage2_readings.py (approach 1 K 4, 5, 6; approach 2 K 4, 5, 6, 9); 10 groups × 5 seeds.
# (i) Split vs rearrangement. For a coarser fit (K_s) and a finer fit (K_l) of the same hold-out group, per facet (articles,
#     child hyperedges) with weighted memberships P: O = P_sᵀ P_l (K_s × K_l); a finer community's main origin = the largest
#     share of its membership mass that sits in one coarser community, max_k O[k,l] ÷ Σ_k O[k,l]. Per fit pair: nesting =
#     Σ_l size_l × main origin_l (size = the finer community's share of membership mass); mixed communities = main origin
#     < 0.6 (share of communities and of mass). All 25 seed pairs of a group. Yardsticks: replicate = the same with another
#     seed of K_s in place of the finer fit (how one-to-one two estimates of the same K map; 20 ordered seed pairs) — a pure
#     split should nest about as cleanly; chance = the finer fit's rows shuffled (2 shuffles per pair). Excess over the
#     replicate and chance-adjusted nesting (real − chance) ÷ (1 − chance) reported. Consistency across groups: seed 1 of
#     each group, each finer community's main origin (against seed 1 of K_s in the same group) and its reproducibility across
#     groups (best cosine to any community of seed 1 in the other 9 groups, chance-adjusted with shuffled articles), averaged
#     separately over mixed and single-parent communities.
# (ii) Held-out gain per domain (measures.json heldout_two_part): existence gain = within-class AP − degree-only reference
#     (tie weights), value gain = partial Spearman − degree-only reference, per relation; semantic = mean of child×article
#     and parent×child (D1-M1 "semantic-equal"); social = the approach's affiliation relation (approach 1 author×affiliation,
#     approach 2 article×affiliation). The hidden cells of a group are the same at every K (drawn once per group), so K
#     differences are paired by group: K − K 4, mean ± SE over the 10 groups (group means over seeds).
# (iii) Domain presence per community, aligned numbering (aligned.json; fitted numbering beside it — RL-471) (domain_presence: relative presence = K × the community's share of the
#     reconstructed tie weight of the domain's relations, mean over relations; 1 = fair share). Per fit: smallest semantic
#     and social presence over communities, share of communities below 0.5 in a domain (the mono-domain rule's "present"
#     level), share present (≥ 0.5) in both, the same with 0.25; mean over seeds, then mean ± SE over groups. No balance
#     target (owner: an exact domain balance is not a justified target); levels only.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_k_readings --out fit/results/stage2/stage2_k_readings.json --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json, math
from collections import defaultdict
from itertools import product
from multiprocessing import Pool
import numpy as np
from .stage2_readings import stage2_cells, _cos_best, CELLS

PAIRS = {1: ((4, 5), (4, 6), (5, 6)), 2: ((4, 5), (4, 6), (5, 6), (4, 9), (6, 9))}
FACETS = ("article", "child")
MIXED = 0.6
SOCIAL_REL = {1: "author_affiliation", 2: "article_affiliation"}
SEM_REL = ("child_article", "parent_child")


def nest(Ps, Pl):
    O = Ps.T @ Pl
    main = O.max(0) / np.maximum(O.sum(0), 1e-300)
    size = Pl.sum(0) / Pl.sum()
    mixed = main < MIXED
    return {"nesting": float((size * main).sum()), "mixed_share": float(mixed.mean()), "mixed_mass": float(size[mixed].sum())}, main


def load_group(dirs):
    from .aggregate import load_fit, load_UZ
    from . import measures as M
    out = []
    for d in dirs:
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        U, Z = load_UZ(d)
        wm = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
        al = json.load(open(os.path.join(d, "aligned.json")))
        out.append({"seed": f["job"]["seed"], "P": {fa: wm[fa]["P"] for fa in FACETS}, "meas": f["measures"],
                    "dp_aligned": al["domain_presence"]})
    return sorted(out, key=lambda x: x["seed"])


def unit(task):
    a, g, cells = task                                  # cells: {K: dirs}
    F = {K: load_group(ds) for K, ds in cells.items()}
    rng = np.random.default_rng([a, g, 469])
    res = {"approach": a, "group": g, "nest": {}, "heldout": {}, "presence": {}, "presence_fitted_numbering": {}}
    # (i)
    for Ks, Kl in PAIRS[a]:
        if Ks not in F or Kl not in F:
            continue
        r = {}
        for fa in FACETS:
            real, rep, ch = [], [], []
            for x, y in product(F[Ks], F[Kl]):
                real.append(nest(x["P"][fa], y["P"][fa])[0])
                for _ in range(2):
                    Q = y["P"][fa]; ch.append(nest(x["P"][fa], Q[rng.permutation(len(Q))])[0]["nesting"])
            for x, y in product(F[Ks], F[Ks]):
                if x["seed"] != y["seed"]:
                    rep.append(nest(x["P"][fa], y["P"][fa])[0])
            m = lambda L, q: float(np.mean([v[q] for v in L]))
            r[fa] = {"nesting": m(real, "nesting"), "mixed_share": m(real, "mixed_share"), "mixed_mass": m(real, "mixed_mass"),
                     "replicate_nesting": m(rep, "nesting"), "replicate_mixed_share": m(rep, "mixed_share"),
                     "chance_nesting": float(np.mean(ch))}
            r[fa]["excess_over_replicate"] = r[fa]["nesting"] - r[fa]["replicate_nesting"]
            r[fa]["chance_adjusted"] = (r[fa]["nesting"] - r[fa]["chance_nesting"]) / (1 - r[fa]["chance_nesting"])
            r[fa]["replicate_chance_adjusted"] = (r[fa]["replicate_nesting"] - r[fa]["chance_nesting"]) / (1 - r[fa]["chance_nesting"])
        res["nest"][f"{Ks}-{Kl}"] = r
    # (ii)
    for K, fs in F.items():
        rows = []
        for x in fs:
            tp = x["meas"]["heldout_two_part"]
            ex = {rr: tp[rr]["ap_within_class"] - tp[rr]["baseline_weights_ap_within_class"] for rr in tp}
            va = {rr: tp[rr]["value_partial_spearman"] - tp[rr]["baseline_value_partial_spearman"] for rr in tp
                  if "value_partial_spearman" in tp[rr]}             # the affiliation relation is binary: no value score
            rows.append({"semantic_existence": float(np.mean([ex[rr] for rr in SEM_REL])), "social_existence": ex[SOCIAL_REL[a]],
                         "semantic_value": float(np.mean([va[rr] for rr in SEM_REL])),
                         **{f"existence_{rr}": v for rr, v in ex.items()}})
        res["heldout"][K] = {q: float(np.mean([rw[q] for rw in rows])) for q in rows[0]}
    # (iii)
    for numbering, K, fs in [(n, K, fs) for n in ("aligned", "fitted") for K, fs in F.items()]:
        rows = []
        for x in fs:
            # aligned numbering = main (E2: presence by domain needs one number = one group in every facet; RL-471)
            dp = x["dp_aligned"] if numbering == "aligned" else x["meas"]["domain_presence"]
            s = np.array(dp["semantic"]["mean"]); o = np.array(dp["social"]["mean"])
            rows.append({"min_semantic": float(s.min()), "min_social": float(o.min()),
                         "below_0.5_semantic": float((s < 0.5).mean()), "below_0.5_social": float((o < 0.5).mean()),
                         "both_ge_0.5": float(((s >= 0.5) & (o >= 0.5)).mean()), "below_0.25_any": float(((s < 0.25) | (o < 0.25)).mean()),
                         "max_social": float(o.max()), "max_semantic": float(s.max())})
        res["presence" if numbering == "aligned" else "presence_fitted_numbering"][K] = {q: float(np.mean([rw[q] for rw in rows])) for q in rows[0]}
    # seed-1 memberships for the across-group consistency of mixed communities
    res["_seed1"] = {K: fs[0]["P"]["article"] for K, fs in F.items() if fs and fs[0]["seed"] == 1}
    return res


def across(units):
    out = {}
    for a in PAIRS:
        us = {u["group"]: u["_seed1"] for u in units if u["approach"] == a}
        rng = np.random.default_rng([a, 7])
        for Ks, Kl in PAIRS[a]:
            mixed_r, single_r = [], []
            for g, S in us.items():
                if Ks not in S or Kl not in S:
                    continue
                _, main = nest(S[Ks], S[Kl])
                others = [T[Kl] for h, T in us.items() if h != g and Kl in T]
                if not others:
                    continue
                rep = np.mean([_cos_best(S[Kl], Q) for Q in others], 0)
                ch = np.mean([_cos_best(S[Kl], Q[rng.permutation(len(Q))]) for Q in others], 0)
                adj = (rep - ch) / (1 - ch)
                mixed_r += adj[main < MIXED].tolist(); single_r += adj[main >= MIXED].tolist()
            out[f"approach_{a}_{Ks}-{Kl}"] = {"mixed_n": len(mixed_r), "mixed_repro_adj": float(np.mean(mixed_r)) if mixed_r else None,
                                              "single_n": len(single_r), "single_repro_adj": float(np.mean(single_r)) if single_r else None}
    return out


def _ms(x):
    x = np.array(x, float)
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None}


def summarise(units):
    S = {}
    for a in PAIRS:
        us = [u for u in units if u["approach"] == a]
        s = {"nest": {}, "heldout": {}, "heldout_minus_K4": {}, "presence": {}}
        for p in us[0]["nest"]:
            s["nest"][p] = {fa: {q: _ms([u["nest"][p][fa][q] for u in us]) for q in us[0]["nest"][p][fa]} for fa in FACETS}
        for K in us[0]["heldout"]:
            s["heldout"][K] = {q: _ms([u["heldout"][K][q] for u in us]) for q in us[0]["heldout"][K]}
            if K != 4:
                s["heldout_minus_K4"][K] = {q: _ms([u["heldout"][K][q] - u["heldout"][4][q] for u in us]) for q in us[0]["heldout"][K]}
            s["presence"][K] = {q: _ms([u["presence"][K][q] for u in us]) for q in us[0]["presence"][K]}
            s.setdefault("presence_fitted_numbering", {})[K] = {q: _ms([u["presence_fitted_numbering"][K][q] for u in us])
                                                                for q in us[0]["presence_fitted_numbering"][K]}
        S[f"approach_{a}"] = s
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--only", help="approach:group, for a test")
    a = ap.parse_args()
    by = defaultdict(dict)
    for x, K, r, g, ds in stage2_cells():
        by[(x, g)][K] = ds
    tasks = [(x, g, c) for (x, g), c in sorted(by.items())]
    if a.only:
        x, g = map(int, a.only.split(":")); tasks = [t for t in tasks if (t[0], t[1]) == (x, g)]
    print(len(tasks), "tasks", flush=True)
    with Pool(a.workers) as p:
        units = []
        for u in p.imap_unordered(unit, tasks):
            units.append(u); print(f"  approach {u['approach']} group {u['group']} ({len(units)}/{len(tasks)})", flush=True)
    acr = across(units)
    for u in units:
        u.pop("_seed1")
    units.sort(key=lambda u: (u["approach"], u["group"]))
    json.dump({"cells": {str(k): v for k, v in CELLS.items()}, "summary": summarise(units) if not a.only else None,
               "mixed_vs_single_across_groups": acr, "per_group": units}, open(a.out, "w"), indent=1, default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
