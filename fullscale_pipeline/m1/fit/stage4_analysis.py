# Stage 4 — analysis of the final refit (ticket 107). Specification: plans/ticket107_layer2/stage4_analysis_spec.md
# (decisions RL-622–630; owner 2026-12-14: "I approve the medoid details; start writing the analysis script"). Written
# before any stage-4 measurement is read. Saved fits only; no new fits. The owner submits it (CSF job).
#
# Fits: stage "stage4", approaches 1 and 2, seeds 1–100, K 4, all cells (no hold-out groups, no held-out measure).
# Aligned community numbering throughout (M1_ALIGNED=1, RL-260; mode-rule revision 3, RL-629).
#
# Steps (spec order; step 7, community contents, is postponed by the owner, O6, RL-626):
#   1 run integrity: convergence; five vetoes per seed — ghost, alignment (both read from the post-processing's
#     _aggregate_aligned.json, fit/aggregate.group_checks), child×article requirement T1 (own cell > half of the
#     community's child×article tie weight on both sides), mono-domain (aligned per-fit flags); the stability gate, fifth veto since RL-632
#     (same file); counts, and the flag rule O9 (> 20 % of an approach's seeds failing one check → owner).
#   2 solution landscape: chance-adjusted Track A (C5) for all 4,950 seed pairs, model level and per facet, Track B
#     beside; matching quality: normalised purity per facet and community, ⟨p,q⟩ / max(‖p‖², ‖q‖²) on the facet's active
#     entities, with cosine and norm ratio (revision 1), zero-mass columns → forced (flagged); whole-solution distance
#     d = 1 − min over matched facets (journals excluded, C3) and communities; supplements to the minimum (revision 4);
#     permutation null of the whole procedure (revision 2: one seed's rows shuffled within each facet, matching redone);
#     joint vs own matching per facet; cycle consistency over 2,000 random triples; clustering (founding = lowest-loss
#     seed, never updated, loss order; same solution iff d ≤ 0.5; modes ≥ 5 seeds; revision 5) with 100 random orders as
#     sensitivity; leave-one-facet-out clustering; leave-one-out empirical coverage (revision 6) and the top-up rule
#     (< 0.9 → 50 more seeds, the owner submits).
#   3 reported model (O4, RL-627/630): medoid of the largest mode = among the seeds of the largest mode that pass the
#     five vetoes (the four + the stability gate, owner 2026-12-14, RL-632; method-quality flag to the owner if the
#     seed with the highest agreement fails the gate), the highest mean model-level A_adj with all other seeds of the mode; failing → next; equal largest
#     modes → flagged, the owner decides (each medoid reported). Beside: the lowest-loss seed passing the vetoes (final
#     total training loss, O1; data loss beside) with the loss gap against the seed SD; the medoid over all seeds.
#   4 contents of the reported model, with the distribution over the 100 seeds: captured share c_r, pull share p_r and
#     realised share s_r; community mass per relation; domain presence and two-domain communities; off-diagonal share of
#     reconstructed tie weight; T1 margins; genre share of each community's child-side tie weight; journal-shaped
#     communities (999 shuffles; RL-444 contingency); approach 2: team-shaped communities, closure ratio of
#     article×article.
#   5 entity certainty (O5 (b)): per facet, each seed matched on its own to the reported model; average membership over
#     seeds p̄, its SE per community, the share of seeds whose main community equals the reported model's; weighted and
#     unweighted (C2); by tie-count band; covered and placed shares. Per-entity arrays stay on RDS.
#     Uniform model (RL-645/648): per relational matrix the loss removed by the degree-only reference and by the fit,
#     both relative to the uniform model's loss (block "uniform_model").
#   6 approaches side by side: agreement on the shared facets (reported vs reported; all 10,000 cross pairs; within-
#     approach yardstick); derived memberships of persons with ≥ 2 articles (stage-3 3a M4; with the SD over pairs, RL-648); people and idea coherence
#     (uniform and degree-corrected excess, idea correlation; linked-minus-unlinked difference L − M, DECIDED RL-649).
#   Modes (spec §3.5; owner 2026-12-14: "Yes, add the per-mode measurements to the script"; RL-637): if an approach has
#     ≥ 2 modes, step 3 also gives each other mode's medoid (same rule as the reported model) with its agreement and
#     distance to the reported model and its loss against the main mode; steps 4–6 give every quantity within each mode
#     and each other mode minus the main mode (yardsticks: main-mode seed SD and SE of the difference); step 5 within a
#     mode matches each seed to the mode's own medoid, and the entity difference between modes (largest |Δp̄|, main
#     community differs) is set against draws of as many main-mode seeds (N_MODE_DRAWS); step 6 per combination of modes.
#   Modes compared (RL-639/640; owner 2026-12-15: "you can add medoid comparison (RL-639) and this sharpness / top-50
#     breakdown to fit/stage4_analysis.py"): with ≥ 2 modes, the reported model vs each other mode's reference seed (per
#     facet A_adj, main community differs, normalised purity incl. own matching, flow, sizes, argmax transitions; community
#     mass, domain presence, relation loss; tie-weighted co-membership and the correlation of tie co-membership, DECIDED
#     RL-640), each against the reported model vs the other main-mode seeds; change between and within modes by sharpness
#     bin (SHARP_EDGES) and for the TOP_N entities with the largest loading per community and facet. Block "modes_compared".
#     RL-642 (owner 2026-12-15: "yes, extend sharpness / top-50 breakdown to approach 2's single family"): the within part
#     (reported model vs every other seed of its mode, or of the single family) for every approach with a reported model.
# Graphs (C7): PNG per distribution in the output folder.
# Usage (fullscale_pipeline/m1):
#   PYTHONPATH=. python -m fit.stage4_analysis --workers 16 --out-dir fit/results/stage4
#   (--root / --stage for other locations; --test runs on a few unconverged smoke-test fits)
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, itertools, json, time
from collections import Counter
from multiprocessing import get_context
import numpy as np

from . import data as D, measures as M
from . import d1_analysis as A
from .aggregate import load_fit, load_UZ, load_entity, _rds_of, latest_fits
from .start_test_analysis import anchor_guard
from .start_test2_analysis import offdiag
from .closure_check import one as closure_one
from .stage2_dc_coherence import pair_sets, readings as coherence_readings
from .stage3_analysis import team_shaped, co_author_groups, author_readings, band_index, band_name, BANDS

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
STAGE = "stage4"
# vetoes for the choice of the reported model: the four of RL-622 and, owner 2026-12-14 (RL-632), the stability gate
VETOES = ("ghost", "alignment", "T1", "mono_domain", "gate")
THR, MIN_MODE, COVERAGE_C, FLAG_FRACTION, COVERAGE_TARGET = 0.5, 5, 0.5, 0.2, 0.9
N_ORDERS, N_TRIPLES = 100, 2000
N_MODE_DRAWS = 200          # spec §3.5 (RL-637): draws of main-mode seeds for the yardstick of an entity difference
TOP_N = 50                  # RL-640 (owner 2026-12-15): the 50 entities with the largest loading per community and facet
SHARP_EDGES = (0.40, 0.55, 0.70, 0.85)       # RL-640: sharpness (largest weighted membership) bins
SHARP_LABELS = ("<0.40", "0.40-0.55", "0.55-0.70", "0.70-0.85", ">=0.85")
QS = (0.05, 0.25, 0.5, 0.75, 0.95)
_G = {}


# ============================================================================================== small helpers
def uniform_model_loss(rd):
    """Generalised KL (training loss, β 1) of the uniform model: every fitted cell = S / number of fitted cells, the
    KL-optimal constant (owner-approved 2026-12-15, RL-645; as the RL-645 scratch script)."""
    import torch
    from .loss import RelationTensors, relation_loss
    T_ = lambda v: torch.as_tensor(np.asarray(v, float)[:, None], dtype=torch.float64)
    n, m = rd.shape
    rows = int(np.asarray(rd.obs_row_mask).sum())
    cells = rows * m - (rows if rd.diag_masked else 0) - len(rd.hid_row)
    c = float(rd.tie_val.sum()) / cells
    return float(relation_loss(T_(np.full(n, c)), torch.ones(1, 1, dtype=torch.float64), T_(np.ones(m)), RelationTensors(rd), 1))


def qd(v):
    v = np.asarray([x for x in v if x is not None and np.isfinite(x)], float)
    if not len(v):
        return None
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else None, "n": int(len(v)),
            **{f"q{int(100 * q)}": float(np.quantile(v, q)) for q in QS}}


def two(v, ok):
    """Owner 2026-12-14 (RL-631): a quantity over seeds reported twice — all converged seeds and only the seeds passing the
    vetoes (VETOES) — with the difference of means and the seed-to-seed SD over all seeds as its yardstick."""
    v = np.asarray([np.nan if x is None else x for x in v], float); ok = np.asarray(ok, bool)
    a, p = qd(v), qd(v[ok])
    out = {"all": a, "passing": p}
    if a and p:
        d = p["mean"] - a["mean"]; sd = a["sd"]
        out.update(difference_of_means=d, seed_sd_all=sd, difference_in_seed_sd=(d / sd) if sd else None)
    return out


def by_modes(v, groups, ok):
    """Spec §3.5 (owner 2026-12-14: "Yes, add the per-mode measurements to the script"; RL-637): a quantity over seeds
    within each mode (all / passing seeds of the mode, as two()), and each other mode minus the main mode (groups[0]) with
    two yardsticks: the main mode's seed SD and the SE of the difference, √(sd_main²/n_main + sd_mode²/n_mode)."""
    v = np.asarray([np.nan if x is None else x for x in v], float); ok = np.asarray(ok, bool)
    out = {lab: two(v[idx], ok[idx]) for lab, idx in groups}
    mlab, midx = groups[0]
    for lab, idx in groups[1:]:
        dd = {}
        for sname, use in (("all", np.ones(len(v), bool)), ("passing", ok)):
            a = v[[i for i in midx if use[i]]]; b = v[[i for i in idx if use[i]]]
            a, b = a[np.isfinite(a)], b[np.isfinite(b)]
            if len(a) < 2 or len(b) < 2:
                dd[sname] = None; continue
            d = float(b.mean() - a.mean()); sd = float(a.std(ddof=1))
            se = float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
            tol = 1e-9 * max(1.0, float(np.abs(a).mean()))      # an SD or SE at round-off level counts as 0
            dd[sname] = {"difference": d, "seed_sd_main": sd, "difference_in_seed_sd": d / sd if sd > tol else None,
                         "se_of_difference": se, "difference_in_se": d / se if se > tol else None,
                         "seeds_main_mode": int(len(a)), "seeds_mode": int(len(b))}
        out[f"{lab}_minus_{mlab}"] = dd
    return out


def norm_purity(P, Q):
    """Normalised purity per community (RL-629): ⟨p,q⟩ / max(‖p‖², ‖q‖²); cosine; norm ratio; zero-mass flag."""
    ip = (P * Q).sum(0); a, b = (P ** 2).sum(0), (Q ** 2).sum(0)
    zero = (a <= 0) | (b <= 0)
    pi = np.where(zero, 0.0, ip / np.maximum(np.maximum(a, b), 1e-300))
    cos = np.where(zero, 0.0, ip / np.maximum(np.sqrt(a * b), 1e-300))
    ratio = np.where(zero, 0.0, np.sqrt(np.minimum(a, b) / np.maximum(np.maximum(a, b), 1e-300)))
    return pi, cos, ratio, zero


def joint_perm(w1, w2, facets):
    return M.match(w1, w2, facets)


def own_perm(w1, w2, f):
    return M.match(w1, w2, [f])


# ============================================================================================== pass 1: per seed
def seed_pass1(d):
    f = load_fit(d); j = f["job"]; a = j["approach"]
    if _G.get("test"):
        f["result"]["converged"] = True
    rds = _rds_of(j); by = {rd.name: rd for rd in rds}
    U, Z = load_UZ(d)
    rel = {r: tuple(v) for r, v in f["result"]["relations"].items()}
    wm = M.weighted_memberships(U, Z, rel)
    unw = {x: U[x] / np.maximum(U[x].sum(1, keepdims=True), 1e-300) for x in U}
    cov = M.entity_coverage(U, Z, rds)
    ent = load_entity(d)
    res = f["result"]; meas = f["measures"]
    # T1 and its margins (anchor guard on the child×article parts table)
    Pca, _ = M.parts(U, Z, by["child_article"])
    dg = np.diag(Pca); rw, cw = Pca.sum(1), Pca.sum(0)
    margin = np.minimum(dg / np.maximum(rw, 1e-300), dg / np.maximum(cw, 1e-300)) - 0.5
    ag = anchor_guard(Pca)
    # genre share of each community's child-side child×article tie weight (pass3_readings.t1_profile, every community)
    lab = _G["genre"]; ca = by["child_article"]
    Aa, Bc, z = U["article"], U["child"], Z["child_article"]
    r, c, v = ca.tie_row, ca.tie_col, ca.tie_val
    AZ = Aa[r] @ z; xh = (AZ * Bc[c]).sum(1); resp = AZ * Bc[c] / np.maximum(xh, 1e-300)[:, None]
    tot = (resp * v[:, None]).sum(0)
    genre = (resp * (v * (lab[c] == "G"))[:, None]).sum(0) / np.maximum(tot, 1e-300)
    # community mass per relation: (row + column sum of the parts table) / 2 / total reconstructed tie weight
    mass = {}
    for name, rd in by.items():
        Pp, T = M.parts(U, Z, rd, floor_zero=None)
        mass[name] = (0.5 * (Pp.sum(1) + Pp.sum(0)) / max(T, 1e-300)).tolist()
    od = offdiag(f, by); cl = closure_one(f, by)
    # RL-640 (owner 2026-12-15): per facet and community, the TOP_N active entities with the largest loading (column of U)
    act = _G["act"][a]
    top = {x: np.stack([np.argsort(-np.where(act[x], U[x][:, k], -np.inf), kind="stable")[:TOP_N]
                        for k in range(U[x].shape[1])]).astype(np.int64) for x in U if x in act}
    dp = meas["domain_presence"]; S = np.array(dp["semantic"]["mean"]); O = np.array(dp["social"]["mean"])
    mono = meas["mono_flags"]["mono_domain"] if isinstance(meas.get("mono_flags"), dict) else meas.get("mono_flags")
    m3 = A.loss_shares(res["final_relation_loss"], _G["ref_loss"][a], {n: rd.weight for n, rd in by.items()})
    coh = {e: coherence_readings(wm["article"]["P"], _G["n_art"], *rs) for e, rs in _G["pairsets"][a].items()}
    from .d1_extra import idea_from_P
    idea = idea_from_P(wm["article"]["P"], _G["content"])
    row = {"dir": d, "seed": j["seed"], "approach": a, "converged": bool(res["converged"]), "epochs": res["epochs"],
           "loss": float(res["loss_history"][-1]), "data_loss": float(res["data_loss_history"][-1]),
           "T1_fails": bool(ag["n_communities_over_half"] < len(dg)), "T1_margin": margin.tolist(),
           "anchor_within_share": ag["within_share"], "genre_share": genre.tolist(),
           "genre_share_corpus": float(v[lab[c] == "G"].sum() / v.sum()),
           "mono_fails": bool(len(mono) > 0) if mono is not None else None, "mono_flags": mono,
           "presence_semantic": S.tolist(), "presence_social": O.tolist(),
           "two_domain": int(((S >= 0.5) & (O >= 0.5)).sum()),
           "mass": mass, "offdiag_share": {n: v_["offdiag_share"] for n, v_ in od.items()},
           "closure_ratio": {n: v_["ratio_between"] for n, v_ in cl.items()},
           "c_r": m3["c"], "s_r": m3["s"], "p_r": m3["p"], "coherence": coh, "idea": idea,
           "rel_loss": {k: float(v) for k, v in res["final_relation_loss"].items()}}
    arrays = {"wm": wm, "unw": unw, "cov": cov, "top": top,
              "reproduced": {x: ent[x]["reproduced_share"] for x in ent},
              "reproduced0": {x: ent[x]["reproduced_share_degree_only"] for x in ent}}
    return row, arrays


# ============================================================================================== pass 2: per seed
def seed_pass2(i):
    """Tests that need the approach's entity set (C4): journal-shaped and (approach 2) team-shaped communities."""
    a = _G["cur"]; w = _G["W"][a][i]; placed = _G["placed"][a]
    rng = np.random.default_rng([4, a, i, 444])
    keep = placed["article"]; jour = _G["journal_of_article"]; kj = keep & (jour >= 0)
    _, lab = np.unique(jour[kj], return_inverse=True); J = int(lab.max()) + 1 if kj.any() else 0
    out = {"journal_shaped": A.journal_shaped(w["article"]["P"][kj], lab, J, rng) if J else None}
    if a == 2:
        team = _G["team_of_article"]
        out["team_shaped"] = team_shaped(w["article"]["P"][keep], team[keep], rng)
    return i, out


# ============================================================================================== pairs within an approach
def pair_task(ij):
    i, j = ij; a = _G["cur"]; W = _G["W"][a]; PL = _G["placed"][a]; ACT = _G["act"][a]; MF = _G["mf"][a]
    rng = np.random.default_rng([4, a, i, j])
    w1, w2 = W[i], W[j]
    w2s = M._shuffled(w2, rng)           # one row shuffle per facet: Track A/B chance and the null of the mode rule
    FA = sorted(w1)                      # Track A/B as the stability gate and stage 2 (all facets, measures.stability)
    real = M.track_pair(w1, w2, PL, FA); ch = M.track_pair(w1, w2s, PL, FA)
    adj = lambda r, c: (r - c) / (1 - c) if c < 1 else float("nan")
    out = {"A": adj(real["A_model"], ch["A_model"]), "B": adj(real["B_model"], ch["B_model"]),
           "A_facet": {f: adj(real["A"][f], ch["A"][f]) for f in FA}, "B_facet": {f: adj(real["B"][f], ch["B"][f]) for f in FA}}
    perm = joint_perm(w1, w2, MF); perm_null = joint_perm(w1, w2s, MF)
    out["perm"] = perm.tolist()
    fac, fac_null, own_same = {}, {}, {}
    for f in MF:
        m = ACT[f]
        P, Q = w1[f]["P"][m], w2[f]["P"][m][:, perm]
        pi, cos, ratio, zero = norm_purity(P, Q)
        k = int(np.argmin(pi)); colmass = P.sum(0)
        fac[f] = {"min": float(pi[k]), "k": k, "cos": float(cos[k]), "ratio": float(ratio[k]), "zero": bool(zero.any()),
                  "below": int((pi < THR).sum()), "mass_below": float(colmass[pi < THR].sum() / max(colmass.sum(), 1e-300)),
                  "all": pi.tolist()}
        pn, _, _, _ = norm_purity(P, w2s[f]["P"][m][:, perm_null])
        fac_null[f] = {"min": float(pn.min()), "all": pn.tolist()}
        own_same[f] = float((own_perm(w1, w2, f) == perm).mean())
    out["purity"] = fac; out["purity_null"] = fac_null; out["own_equals_joint"] = own_same
    out["d"] = 1 - min(v["min"] for v in fac.values()); out["d_null"] = 1 - min(v["min"] for v in fac_null.values())
    out["d_facet"] = {f: 1 - v["min"] for f, v in fac.items()}
    return (i, j), out


def cluster(order, D_, thr=THR):
    """Founding-seed clustering (revision 5): seeds in the given order; a seed joins the nearest existing centre if its
    distance is ≤ thr, else founds a new cluster; centres are never updated."""
    centres, lab = [], {}
    for i in order:
        if centres:
            dd = [D_[i, c] for c in centres]; k = int(np.argmin(dd))
            if dd[k] <= thr:
                lab[i] = k; continue
        centres.append(i); lab[i] = len(centres) - 1
    return centres, lab


def clusters_summary(order, D_):
    centres, lab = cluster(order, D_)
    sizes = np.bincount([lab[i] for i in order], minlength=len(centres))
    return centres, lab, sizes


def empirical_coverage(order, D_):
    fall = 0
    for s in order:
        rest = [i for i in order if i != s]
        cs, _ = cluster(rest, D_)
        fall += int(min(D_[s, c] for c in cs) <= THR)
    return fall / len(order)


# ============================================================================================== step 5 within modes
def mode_entities(a, f, G, GR, ri, Pw, Pu, W, UW, pl, bands, save, raw):
    """Spec §3.5 / method note §6 (RL-637): entity measurements within each mode, and the difference between modes.
    Within a mode: each seed of the mode matched on its own (facet f, C3) to the mode's reference seed (the reported model
    for the main mode, the mode's medoid otherwise); p̄, its SE, and the share of the mode's seeds whose main community
    equals the reference's. Difference from the main mode: both modes' seeds in the reported model's numbering (each seed
    matched on its own to it, as step 5 over all seeds); per entity the largest |p̄_mode − p̄_main| over communities and
    whether the main community of p̄ differs. Yardstick: N_MODE_DRAWS draws of as many seeds as the mode has from the
    main mode, compared with the rest of the main mode (the difference expected from that many seeds of one mode)."""
    out = {}
    mlab, midx = G[0]
    for name, Xf, src in (("weighted", Pw, lambda s: W[s][f]["P"]), ("unweighted", Pu, lambda s: UW[s][f])):
        res = {}
        Xm = Xf[midx]; pm = Xm.mean(0)
        for (glab, idx), ref in zip(G, GR):
            if ref == ri:
                X = Xf[idx]
            else:
                X = np.stack([src(s)[:, own_perm(W[ref], W[s], f)] for s in idx])
            pbar = X.mean(0)
            se = X.std(0, ddof=1) / np.sqrt(len(idx)) if len(idx) > 1 else np.zeros_like(pbar)
            main = (X.argmax(2) == X[idx.index(ref)].argmax(1)[None, :]).mean(0)
            res[glab] = {"seeds": len(idx), "reference_seed": raw[a]["seeds"][ref], "main_share": qd(main[pl]),
                         "se_max": qd(se.max(1)[pl]), "pbar_largest": qd(pbar.max(1)[pl]),
                         "by_band": {band_name(k): {"entities": int((pl & (bands == k)).sum()),
                                                    "main_share": qd(main[pl & (bands == k)]),
                                                    "se_max": qd(se.max(1)[pl & (bands == k)])} for k in range(len(BANDS))}}
            save[f"{f}__{name}__pbar__{glab}"] = pbar.astype(np.float32)
            save[f"{f}__{name}__se__{glab}"] = se.astype(np.float32)
            save[f"{f}__{name}__main_share__{glab}"] = main.astype(np.float32)
            if glab == mlab:
                continue
            po = Xf[idx].mean(0)
            dmax = np.abs(po - pm).max(1); flip = po.argmax(1) != pm.argmax(1)
            k_ = len(idx); yd, yf = [], []
            if len(midx) > k_:
                S_all = Xm.sum(0); rng = np.random.default_rng([5, a, k_, len(midx)])
                for _ in range(N_MODE_DRAWS):
                    dr = rng.choice(len(midx), k_, replace=False)
                    ps = Xm[dr].mean(0); pr = (S_all - Xm[dr].sum(0)) / (len(midx) - k_)
                    yd.append(float(np.abs(ps - pr).max(1)[pl].mean())); yf.append(float((ps.argmax(1) != pr.argmax(1))[pl].mean()))
            res[f"{glab}_minus_{mlab}"] = {
                "numbering": "reported model's (each seed matched on its own, C3)",
                "max_abs_pbar_difference": qd(dmax[pl]), "main_community_differs_share": float(flip[pl].mean()),
                "yardstick": {"note": f"{N_MODE_DRAWS} draws of {k_} main-mode seeds vs the other {len(midx) - k_}",
                              "mean_max_abs_pbar_difference": qd(yd), "main_community_differs_share": qd(yf)},
                "by_band": {band_name(k): {"entities": int((pl & (bands == k)).sum()),
                                           "mean_max_abs_pbar_difference": float(dmax[pl & (bands == k)].mean()) if (pl & (bands == k)).any() else None,
                                           "main_community_differs_share": float(flip[pl & (bands == k)].mean()) if (pl & (bands == k)).any() else None}
                            for k in range(len(BANDS))}}
            save[f"{f}__{name}__max_abs_pbar_difference__{glab}"] = dmax.astype(np.float32)
            if name == "weighted":
                raw[a].setdefault("mode_diff", {})[f] = {"obs": dmax[pl].tolist(), "label": f"{glab} − {mlab}",
                                                         "flip": float(flip[pl].mean()),
                                                         "flip_yardstick_q95": float(np.quantile(yf, 0.95)) if yf else None}
        out[name] = res
    return out


# ============================================================================================== modes compared (RL-639/640)
def _comem(w, rd):
    """Co-membership C_ij = Σ_k p_ik p_jk on the observed ties (i, j) of one relation (label-free; GLOSSARY, RL-640)."""
    return (w[rd.row_facet]["P"][rd.tie_row] * w[rd.col_facet]["P"][rd.tie_col]).sum(1)


def _gini(P):
    """Normalised Gini of each row: Σ_k Σ_l |p_k − p_l| / (2 (K − 1)); 0 = even, 1 = one community."""
    return np.abs(P[:, :, None] - P[:, None, :]).sum((1, 2)) / (2 * (P.shape[1] - 1))


def _ranks(v):
    return np.argsort(np.argsort(v, kind="stable"), kind="stable")


def mc_prepare(a, i):
    """Per reference seed: sharpness (largest weighted membership) and its bin per entity; co-membership on the ties."""
    w = _G["W"][a][i]
    pm = {f: w[f]["P"].max(1) for f in w}
    return {"pmax": pm, "bin": {f: np.digitize(v, SHARP_EDGES) for f, v in pm.items()},
            "comem": {n: _comem(w, rd) for n, rd in _G["rds"][a].items()}}


def mc_task(item):
    """RL-639/640: seed s compared with reference seed r (approach _G["cur"]). Entity measures on active entities (as the
    normalised purity of step 2); A_adj on the C4 entity set (as step 2). detail=True adds the full medoid comparison."""
    r, s, detail = item; a = _G["cur"]
    W, UW, TOPI = _G["W"][a], _G["UW"][a], _G["top"][a]
    ACT, PL, MF, pre = _G["act"][a], _G["placed"][a], _G["mf"][a], _G["mc_pre"][r]
    w1, w2 = W[r], W[s]; FA = sorted(w1)
    rng = np.random.default_rng([6, a, r, s])
    real = M.track_pair(w1, w2, PL, FA); ch = M.track_pair(w1, M._shuffled(w2, rng), PL, FA)
    adj = lambda x, c: (x - c) / (1 - c) if c < 1 else float("nan")
    perm = joint_perm(w1, w2, MF)
    out = {"A_adj_model": adj(real["A_model"], ch["A_model"]), "A_adj_facet": {f: adj(real["A"][f], ch["A"][f]) for f in FA},
           "perm": perm.tolist(), "facet": {}, "tie": {}}
    for f in FA:
        m = ACT[f]; P, Q = w1[f]["P"][m], w2[f]["P"][m][:, perm]; K = P.shape[1]
        a1, a2 = P.argmax(1), Q.argmax(1); diff = a1 != a2
        js = M._js_distance_e(P, Q); b = pre["bin"][f][m]
        pur = norm_purity(P, Q)[0]
        e = {"entities": int(m.sum()), "main_differs": float(diff.mean()),
             "main_differs_unweighted": float((UW[r][f][m].argmax(1) != UW[s][f][m][:, perm].argmax(1)).mean()),
             "purity_min": float(pur.min()),
             "bins": [[int((b == k).sum()), float(diff[b == k].mean()) if (b == k).any() else None,
                       float(js[b == k].mean()) if (b == k).any() else None] for k in range(len(SHARP_LABELS))]}
        if f in TOPI[r] and f in TOPI[s]:
            Pf, Qf = w1[f]["P"], w2[f]["P"][:, perm]; tops = []
            for k in range(K):
                idx = TOPI[r][f][k]; other = set(TOPI[s][f][perm[k]].tolist())
                tops.append({"stay": float((Qf[idx].argmax(1) == k).mean()),
                             "overlap": len(other & set(idx.tolist())) / len(idx),
                             "js": float(M._js_distance_e(Pf[idx], Qf[idx]).mean()),
                             "sharpness_ref": float(pre["pmax"][f][idx].mean())})
            e["top"] = tops
        if detail:
            O = P.T @ Q; own = own_perm(w1, w2, f); T = np.zeros((K, K), int); np.add.at(T, (a1, a2), 1)
            e.update(purity=pur.tolist(), purity_own_matching=norm_purity(P, w2[f]["P"][m][:, own])[0].tolist(),
                     own_equals_joint=float((own == perm).mean()), size_ref=(P.sum(0) / max(P.sum(), 1e-300)).tolist(),
                     size_other=(Q.sum(0) / max(Q.sum(), 1e-300)).tolist(),
                     flow=(O / np.maximum(O.sum(1, keepdims=True), 1e-300)).tolist(), argmax_transition=T.tolist())
        out["facet"][f] = e
    for n, rd in _G["rds"][a].items():
        c1, c2 = pre["comem"][n], _comem(w2, rd); v = rd.tie_val
        out["tie"][n] = {"within_other": float((v * c2).sum() / v.sum()),
                         "corr": float(np.corrcoef(c1, c2)[0, 1]) if c1.std() > 0 and c2.std() > 0 else None}
    return (r, s), out


def modes_compared(a, G, GR, ri, R, seeds, ctx, workers):
    """RL-639/640 (owner 2026-12-15: "you can add medoid comparison (RL-639) and this sharpness / top-50 breakdown to
    fit/stage4_analysis.py"; spec §3.5). The reported model against each other mode's reference seed (its medoid, step 3),
    and the change between modes by entity sharpness and for the TOP_N entities with the largest loading per community.
    Comparisons: the reported model vs every other seed of the main mode ('within', the yardstick); vs every seed of the
    other mode ('between'); the other mode's reference seed vs the other seeds of its mode ('within the other mode'; its
    bins and top lists are that seed's own, in its own numbering)."""
    mlab, midx = G[0]
    _G["cur"] = a; _G["mc_pre"] = {r: mc_prepare(a, r) for r in sorted({ri} | set(GR[1:]))}
    items = [(ri, j, False) for j in midx if j != ri]
    for (glab, idx), gr in zip(G[1:], GR[1:]):
        items += [(ri, j, j == gr) for j in idx] + [(gr, j, False) for j in idx if j != gr]
    with ctx.Pool(workers) as pool:
        res = dict(pool.map(mc_task, items, chunksize=4))
    within = [res[(ri, j)] for j in midx if j != ri]
    FA = sorted(within[0]["facet"]); rels = sorted(within[0]["tie"]); K = len(within[0]["perm"])
    rds, pre, act = _G["rds"][a], _G["mc_pre"][ri], _G["act"][a]
    clean = lambda v: [x for x in v if x is not None]
    mean = lambda v: float(np.mean(clean(v))) if clean(v) else None

    def yard(val, vals):
        vals = clean(vals); q = qd(vals); sd = q["sd"] if q else None
        return {"value": val, "main_mode": q, "main_mode_min": float(min(vals)) if vals else None,
                "main_mode_max": float(max(vals)) if vals else None,
                "difference_in_seed_sd": (val - q["mean"]) / sd if (val is not None and sd) else None}

    def excess(bv, wv):
        """mean between modes minus mean within the main mode; in main-mode seed SD and in SE of the difference (as by_modes)"""
        bv, wv = clean(bv), clean(wv)
        if not bv or len(wv) < 2:
            return None
        d = float(np.mean(bv) - np.mean(wv)); sd = float(np.std(wv, ddof=1))
        se = float(np.sqrt(np.var(wv, ddof=1) / len(wv) + (np.var(bv, ddof=1) / len(bv) if len(bv) > 1 else 0.0)))
        return {"difference": d, "in_seed_sd": d / sd if sd > 0 else None, "in_se": d / se if se > 0 else None}

    loss = np.array([x["loss"] for x in R]); dloss = np.array([x["data_loss"] for x in R])
    sd_main = lambda v: float(np.std(v, ddof=1)) if len(v) > 1 else None
    per_sd = lambda d, sd: d / sd if sd else None
    out = {"note": "RL-639/640. within = reported model vs each other main-mode seed (yardstick); between = reported model vs "
                   "each seed of the other mode; within the other mode = its reference seed vs its other seeds. Joint "
                   "matching (journals excluded). Entity measures on active entities; A_adj on the C4 entity set. Sharpness "
                   "= largest weighted membership in the reference seed; top = TOP_N active entities with the largest "
                   "loading (column of U); stay = share whose main community in the other seed is the matched one; "
                   "overlap = share in the other seed's top list of the matched community.",
           "reference_seed": seeds[ri], "main_mode": mlab, "main_mode_seeds": len(midx), "sharpness_bins": list(SHARP_LABELS),
           "top_n": TOP_N,
           "sharpness_vs_gini_spearman_reference": {f: float(np.corrcoef(_ranks(pre["pmax"][f][act[f]]),
                                                                         _ranks(_gini(_G["W"][a][ri][f]["P"][act[f]])))[0, 1])
                                                     for f in FA},
           "reference_tie_within": {n: float((rd.tie_val * pre["comem"][n]).sum() / rd.tie_val.sum()) for n, rd in rds.items()},
           "other_modes": []}
    # RL-642 (owner 2026-12-15: "yes, extend sharpness / top-50 breakdown to approach 2's single family"): the within part
    # alone — the reported model vs every other seed of its mode (the single family if there is one), by sharpness bin
    # and for the top lists; the same values are the 'within' yardstick of the other-mode comparisons below
    wcol = lambda f, k, c: [w["facet"][f]["bins"][k][c] for w in within]
    wtop = lambda f, k, key: [w["facet"][f]["top"][k][key] for w in within if "top" in w["facet"][f]]
    out["within_main_mode"] = {
        "pairs": len(within),
        "sharpness": {f: [{"bin": lab_, "entities_reference": within[0]["facet"][f]["bins"][k][0],
                           "main_differs": qd(wcol(f, k, 1)), "js_mean": qd(wcol(f, k, 2))}
                          for k, lab_ in enumerate(SHARP_LABELS)] for f in FA},
        "main_differs_all_entities": {f: qd([w["facet"][f]["main_differs"] for w in within]) for f in FA},
        "top": {f: [{"community": k, "sharpness_reference": within[0]["facet"][f]["top"][k]["sharpness_ref"],
                     "stay": qd(wtop(f, k, "stay")), "overlap": qd(wtop(f, k, "overlap")), "js_mean": mean(wtop(f, k, "js"))}
                    for k in range(K)] for f in FA if "top" in within[0]["facet"][f]},
        "correlation_of_tie_comembership": {n: qd([w["tie"][n]["corr"] for w in within]) for n in rels}}
    for (glab, idx), gr in zip(G[1:], GR[1:]):
        btw = [res[(ri, j)] for j in idx]; sec = [res[(gr, j)] for j in idx if j != gr]
        pr = res[(ri, gr)]; perm = pr["perm"]
        skip = ("bins", "top", "main_differs", "main_differs_unweighted", "purity_min")
        rl = sorted(R[ri]["rel_loss"])
        medoid = {
            "reference_seed_other_mode": seeds[gr],
            "A_adj_model": yard(pr["A_adj_model"], [w["A_adj_model"] for w in within]),
            "A_adj_facet": {f: yard(pr["A_adj_facet"][f], [w["A_adj_facet"][f] for w in within]) for f in FA},
            "facet": {f: dict({k: v for k, v in pr["facet"][f].items() if k not in skip},
                              **{k: yard(pr["facet"][f][k], [w["facet"][f][k] for w in within]) for k in skip[2:]})
                      for f in FA},
            "tie": {n: {"within_reference": out["reference_tie_within"][n], "within_other": pr["tie"][n]["within_other"],
                        "within_main_mode_seeds": qd([w["tie"][n]["within_other"] for w in within]),
                        "correlation_of_tie_comembership": yard(pr["tie"][n]["corr"], [w["tie"][n]["corr"] for w in within])}
                    for n in rels},
            "community_mass": {n: {"reference": R[ri]["mass"][n], "other": [R[gr]["mass"][n][p] for p in perm]}
                               for n in sorted(R[ri]["mass"])},
            "presence_semantic": {"reference": R[ri]["presence_semantic"], "other": [R[gr]["presence_semantic"][p] for p in perm]},
            "presence_social": {"reference": R[ri]["presence_social"], "other": [R[gr]["presence_social"][p] for p in perm]},
            "loss": {"total_other_minus_reference": float(loss[gr] - loss[ri]),
                     "total_in_main_mode_seed_sd": per_sd(float(loss[gr] - loss[ri]), sd_main(loss[midx])),
                     "data_other_minus_reference": float(dloss[gr] - dloss[ri]),
                     "data_in_main_mode_seed_sd": per_sd(float(dloss[gr] - dloss[ri]), sd_main(dloss[midx])),
                     "relation": {n: {"other_minus_reference": R[gr]["rel_loss"][n] - R[ri]["rel_loss"][n],
                                      "in_main_mode_seed_sd": per_sd(R[gr]["rel_loss"][n] - R[ri]["rel_loss"][n],
                                                                     sd_main([R[i]["rel_loss"][n] for i in midx]))}
                                  for n in rl}}}
        sharp = {}
        for f in FA:
            col = lambda L, k, c: [x["facet"][f]["bins"][k][c] for x in L]
            sharp[f] = [{"bin": lab_, "entities_reference": within[0]["facet"][f]["bins"][k][0],
                         "main_differs_within_main_mode": qd(col(within, k, 1)), "main_differs_between_mean": mean(col(btw, k, 1)),
                         "main_differs_excess": excess(col(btw, k, 1), col(within, k, 1)),
                         "js_within_main_mode_mean": mean(col(within, k, 2)), "js_between_mean": mean(col(btw, k, 2)),
                         "js_excess": excess(col(btw, k, 2), col(within, k, 2)),
                         "entities_other_reference": sec[0]["facet"][f]["bins"][k][0] if sec else None,
                         "main_differs_within_other_mode_mean": mean(col(sec, k, 1))}
                        for k, lab_ in enumerate(SHARP_LABELS)]
        top = {}
        for f in FA:
            if "top" not in within[0]["facet"][f]:
                continue
            g_ = lambda L, k, key: [x["facet"][f]["top"][k][key] for x in L if "top" in x["facet"][f]]
            top[f] = [{"community": k, "sharpness_reference": within[0]["facet"][f]["top"][k]["sharpness_ref"],
                       "stay_between_mean": mean(g_(btw, k, "stay")), "stay_within_main_mode": qd(g_(within, k, "stay")),
                       "overlap_between_mean": mean(g_(btw, k, "overlap")), "overlap_within_main_mode": qd(g_(within, k, "overlap")),
                       "js_between_mean": mean(g_(btw, k, "js")), "js_within_main_mode_mean": mean(g_(within, k, "js")),
                       "stay_within_other_mode_mean": mean(g_(sec, k, "stay")),
                       "overlap_within_other_mode_mean": mean(g_(sec, k, "overlap"))} for k in range(K)]
        out["other_modes"].append({"mode": glab, "seeds": len(idx), "medoid_comparison": medoid,
                                   "sharpness": sharp, "top": top})
    return out


# ============================================================================================== cross-approach pairs
def cross_task(ij):
    i, j = ij; W1, W2 = _G["W"][1], _G["W"][2]; common, shared, PLX = _G["x_common"], _G["x_shared"], _G["x_placed"]
    rng = np.random.default_rng([4, 12, i, j])
    a = {f: W1[i][f] for f in shared}; b = {f: W2[j][f] for f in shared}
    bs = M._shuffled(b, rng)
    adj = lambda r, c: (r - c) / (1 - c) if c < 1 else float("nan")
    ac, bc = {f: a[f] for f in common}, {f: b[f] for f in common}; bsc = {f: bs[f] for f in common}
    real = M.track_pair(ac, bc, PLX, common); ch = M.track_pair(ac, bsc, PLX, common)
    rj = M.track_pair(a, b, PLX, shared); cj = M.track_pair(a, bs, PLX, shared)
    return (i, j), {"A": adj(real["A_model"], ch["A_model"]), "B": adj(real["B_model"], ch["B_model"]),
                    "A_facet": {f: adj(real["A"][f], ch["A"][f]) for f in common},
                    "A_with_journal_facet": {f: adj(rj["A"][f], cj["A"][f]) for f in shared}}


# ============================================================================================== graphs (C7)
def graphs(rep, raw, out_dir):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig_dir = os.path.join(out_dir, "figures"); os.makedirs(fig_dir, exist_ok=True)
    files = []
    for a in (1, 2):
        R = raw.get(a)
        if R is None:
            continue
        fig, ax = plt.subplots(1, 4, figsize=(18, 3.8))
        ax[0].hist(R["A_pairs"], bins=50, color="#4C72B0"); ax[0].set_title(f"approach {a}: A_adj over seed pairs")
        ax[0].set_xlabel("chance-adjusted Track A (model level)")
        ax[1].hist(R["d_pairs"], bins=50, alpha=0.7, label="observed", color="#4C72B0")
        ax[1].hist(R["d_null_pairs"], bins=50, alpha=0.7, label="null (rows shuffled)", color="#DD8452")
        ax[1].axvline(1 - THR, color="k", ls="--", lw=1); ax[1].legend(); ax[1].set_title("whole-solution distance d")
        ax[1].set_xlabel("d = 1 − min normalised purity")
        L = np.array(R["loss"]); ax[2].hist(100 * (L / L.min() - 1), bins=40, color="#55A868")
        for key, col in (("reported", "r"), ("lowest_loss", "k")):
            s = R.get(key)
            if s is not None:
                ax[2].axvline(100 * (L[s] / L.min() - 1), color=col, lw=1.5, label=key)
        ax[2].legend(); ax[2].set_title("final total training loss"); ax[2].set_xlabel("% above the lowest")
        ax[3].hist(R["mean_agreement"], bins=40, color="#8172B3"); ax[3].set_title("each seed's mean A_adj")
        ax[3].set_xlabel("mean over the other seeds")
        fig.tight_layout(); p = os.path.join(fig_dir, f"stage4_landscape_a{a}.png"); fig.savefig(p, dpi=110); plt.close(fig)
        files.append(p)
        ec = R.get("main_share")
        if ec:
            fig, ax = plt.subplots(1, len(ec), figsize=(3.6 * len(ec), 3.4))
            for k, (f, v) in enumerate(ec.items()):
                ax[k].hist(v, bins=20, range=(0, 1), color="#4C72B0"); ax[k].set_title(f"a{a} {f}")
                ax[k].set_xlabel("share of seeds with the reported model's main community")
            fig.tight_layout(); p = os.path.join(fig_dir, f"stage4_entity_main_share_a{a}.png"); fig.savefig(p, dpi=110)
            plt.close(fig); files.append(p)
        md = R.get("mode_diff")          # spec §3.5 (RL-637): per-entity difference between modes, weighted memberships
        if md:
            fig, ax = plt.subplots(1, len(md), figsize=(3.6 * len(md), 3.4))
            ax = np.atleast_1d(ax)
            for k, (f, v) in enumerate(md.items()):
                ax[k].hist(v["obs"], bins=25, range=(0, 1), color="#C44E52")
                yq = v["flip_yardstick_q95"]
                ax[k].set_title(f"a{a} {f}: main differs {v['flip']:.2f}" + (f" (draws q95 {yq:.2f})" if yq is not None else ""),
                                fontsize=8)
                ax[k].set_xlabel(f"max |Δp̄| over communities, {v['label']}", fontsize=8)
            fig.tight_layout(); p = os.path.join(fig_dir, f"stage4_mode_difference_a{a}.png"); fig.savefig(p, dpi=110)
            plt.close(fig); files.append(p)
        mc = (rep.get("modes_compared") or {}).get(str(a))       # RL-639/640: change by sharpness and for the top lists
        nz = lambda v: np.nan if v is None else v
        if mc and not mc["other_modes"]:          # RL-642: one family — seed-to-seed change by sharpness and for the top lists
            wm_ = mc["within_main_mode"]; FA = sorted(wm_["sharpness"]); x = np.arange(len(SHARP_LABELS))
            fig, ax = plt.subplots(2, len(FA), figsize=(3.2 * len(FA), 6.6), squeeze=False)
            for c, f in enumerate(FA):
                S_ = wm_["sharpness"][f]; q_ = [s["main_differs"] for s in S_]
                ax[0, c].fill_between(x, [nz(q and q["q5"]) for q in q_], [nz(q and q["q95"]) for q in q_], color="#4C72B0", alpha=0.25)
                ax[0, c].plot(x, [nz(q and q["mean"]) for q in q_], "o-", color="#4C72B0", label="reported vs other seeds (5–95 %)")
                ax[0, c].set_xticks(x)
                ax[0, c].set_xticklabels([f"{l}\nn={s['entities_reference']}" for l, s in zip(SHARP_LABELS, S_)], fontsize=6)
                ax[0, c].set_ylim(0, 1); ax[0, c].set_title(f"{f}: share whose main community differs", fontsize=8)
                ax[0, c].set_xlabel("sharpness in the reported model", fontsize=7)
                T_ = wm_["top"].get(f)
                if T_:
                    k = np.arange(len(T_))
                    ax[1, c].bar(k, [nz(t["stay"] and t["stay"]["mean"]) for t in T_], 0.6, color="#4C72B0", alpha=0.5, label="stays")
                    ax[1, c].plot(k, [nz(t["overlap"] and t["overlap"]["mean"]) for t in T_], "k_", ms=18, mew=2,
                                  label=f"top-{TOP_N} overlap")
                    ax[1, c].set_xticks(k); ax[1, c].set_xticklabels([f"c{i}" for i in k]); ax[1, c].set_ylim(0, 1.05)
                    ax[1, c].set_title(f"{f}: {TOP_N} largest loadings per community", fontsize=8)
            ax[0, 0].legend(fontsize=6); ax[1, 0].legend(fontsize=6)
            fig.suptitle(f"approach {a}: reported model (seed {mc['reference_seed']}) vs the other {wm_['pairs']} seeds — change "
                         f"by sharpness (top) and for the {TOP_N} largest loadings (bottom)", fontsize=9)
            fig.tight_layout(); p = os.path.join(fig_dir, f"stage4_within_family_a{a}.png"); fig.savefig(p, dpi=110)
            plt.close(fig); files.append(p)
        for om in (mc or {}).get("other_modes", []):
            FA = sorted(om["sharpness"]); x = np.arange(len(SHARP_LABELS))
            fig, ax = plt.subplots(2, len(FA), figsize=(3.2 * len(FA), 6.6), squeeze=False)
            for c, f in enumerate(FA):
                S_ = om["sharpness"][f]; w_ = [s["main_differs_within_main_mode"] for s in S_]
                ax[0, c].fill_between(x, [nz(q and q["q5"]) for q in w_], [nz(q and q["q95"]) for q in w_], color="#4C72B0", alpha=0.25)
                ax[0, c].plot(x, [nz(q and q["mean"]) for q in w_], "o-", color="#4C72B0", label="within main mode (5–95 %)")
                ax[0, c].plot(x, [nz(s["main_differs_within_other_mode_mean"]) for s in S_], "s--", color="#8172B3",
                              label="within other mode")
                ax[0, c].plot(x, [nz(s["main_differs_between_mean"]) for s in S_], "o-", color="#C44E52", label="between modes")
                ax[0, c].set_xticks(x)
                ax[0, c].set_xticklabels([f"{l}\nn={s['entities_reference']}" for l, s in zip(SHARP_LABELS, S_)], fontsize=6)
                ax[0, c].set_ylim(0, 1); ax[0, c].set_title(f"{f}: share whose main community differs", fontsize=8)
                ax[0, c].set_xlabel("sharpness in the reported model", fontsize=7)
                T_ = om["top"].get(f)
                if T_:
                    k = np.arange(len(T_))
                    ax[1, c].bar(k - 0.2, [nz(t["stay_within_main_mode"] and t["stay_within_main_mode"]["mean"]) for t in T_], 0.4,
                                 color="#4C72B0", alpha=0.5, label="stays, within main mode")
                    ax[1, c].bar(k + 0.2, [nz(t["stay_between_mean"]) for t in T_], 0.4, color="#C44E52", alpha=0.5,
                                 label="stays, between modes")
                    ax[1, c].plot(k - 0.2, [nz(t["overlap_within_main_mode"] and t["overlap_within_main_mode"]["mean"]) for t in T_],
                                  "k_", ms=14, mew=2, label=f"top-{TOP_N} overlap, within")
                    ax[1, c].plot(k + 0.2, [nz(t["overlap_between_mean"]) for t in T_], "_", color="#C44E52", ms=14, mew=2,
                                  label=f"top-{TOP_N} overlap, between")
                    ax[1, c].set_xticks(k); ax[1, c].set_xticklabels([f"c{i}" for i in k]); ax[1, c].set_ylim(0, 1.05)
                    ax[1, c].set_title(f"{f}: {TOP_N} largest loadings per community", fontsize=8)
            ax[0, 0].legend(fontsize=6); ax[1, 0].legend(fontsize=6)
            fig.suptitle(f"approach {a}: reported model (seed {mc['reference_seed']}) vs {om['mode']} — change between modes vs "
                         f"within modes, by sharpness (top) and for the {TOP_N} largest loadings (bottom)", fontsize=9)
            fig.tight_layout(); p = os.path.join(fig_dir, f"stage4_modes_compared_a{a}_{om['mode']}.png"); fig.savefig(p, dpi=110)
            plt.close(fig); files.append(p)
    return files


# ============================================================================================== driver
def run(root, stage, out_dir, rds_out, workers, test=False):
    t0 = time.time()
    b = D.Build(D.BUILD)
    base = os.path.join(root, stage)
    fits = latest_fits([load_fit(os.path.join(base, d)) for d in sorted(os.listdir(base))
                        if os.path.exists(os.path.join(base, d, "measures.json"))])
    by_a = {a: sorted([f for f in fits if f["job"]["approach"] == a], key=lambda f: f["job"]["seed"]) for a in (1, 2)}
    n_found = {a: len(v) for a, v in by_a.items()}
    if not test and any(n != 100 for n in n_found.values()):
        raise SystemExit(f"expected 100 fits per approach, found {n_found}")
    conv = {a: [f for f in v if f["result"]["converged"] or test] for a, v in by_a.items()}
    rep = {"_status": {"stage": stage, "root": root, "build": b.path, "fits_found": n_found,
                       "converged": {a: len(v) for a, v in conv.items()}, "test": test, "aligned_numbering": True,
                       "spec": "plans/ticket107_layer2/stage4_analysis_spec.md"}}
    # shared inputs
    from .generic_hyperedges import labels
    from .d1_extra import _content
    _G.update(test=test, genre=labels(b))
    r_, c_, _ = b.ties("article_journal")
    jour = -np.ones(b.sizes["article"], dtype=np.int64); jour[r_] = c_
    _G.update(journal_of_article=jour, team_of_article=co_author_groups(b))
    _G["ref_loss"], _G["pairsets"], _G["act"], _G["mf"], _G["rds"], _G["unif_loss"] = {}, {}, {}, {}, {}, {}
    for a in (1, 2):
        j0 = conv[a][0]["job"]
        rds = {rd.name: rd for rd in _rds_of(j0)}
        _G["rds"][a] = rds
        _G["ref_loss"][a] = {n: A.degree_only_loss(rd) for n, rd in rds.items()}
        _G["unif_loss"][a] = {n: uniform_model_loss(rd) for n, rd in rds.items()}
        n_art, S = pair_sets(rds, a); _G["n_art"] = n_art; _G["pairsets"][a] = {e: S[e] for e in S}
        act = {}
        for rd in rds.values():
            for fac, idx, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
                m = act.setdefault(fac, np.zeros(n, bool)); m[idx] = True
        _G["act"][a] = act
    _G["content"] = _content(_G["rds"][1])
    # ---------------------------------------------------------------- pass 1
    rows, arrays = {}, {}
    ctx = get_context("fork")
    for a in (1, 2):
        dirs = [f["dir"] for f in conv[a]]
        with ctx.Pool(workers) as pool:
            res = pool.map(seed_pass1, dirs)
        rows[a] = [r for r, _ in res]; arrays[a] = [x for _, x in res]
    print(f"pass 1 done ({time.time() - t0:.0f} s)", flush=True)
    _G["W"] = {a: [x["wm"] for x in arrays[a]] for a in (1, 2)}
    # entity set C4 and placed rule (reported)
    _G["placed"], placed_rule = {}, {}
    for a in (1, 2):
        _G["placed"][a] = M.covered_entities([x["cov"] for x in arrays[a]], COVERAGE_C)
        placed_rule[a] = {f: M.placed_entities([x["reproduced"][f] for x in arrays[a]], arrays[a][0]["reproduced0"][f])
                          for f in arrays[a][0]["reproduced"]}
        _G["mf"][a] = sorted(f for f in _G["W"][a][0] if f != "journal")
    # ---------------------------------------------------------------- step 1: vetoes and gate
    agg_path = os.path.join(base, "_aggregate_aligned.json")
    agg = json.load(open(agg_path)) if os.path.exists(agg_path) else None
    step1 = {}
    for a in (1, 2):
        seeds = [r["seed"] for r in rows[a]]
        g = None
        if agg is not None:
            for ck, e in agg.items():
                if ck != "_status" and json.loads(ck)["approach"] == a:
                    g = next(iter(e["per_K"].values()))["groups"][0]
        lookup = (lambda key: {s: v for s, v in zip(g["seeds"], g[key])}) if g else (lambda key: {})
        gh, al, gt = lookup("ghost_fails"), lookup("alignment_fails"), lookup("gate_fails")
        checks = {"ghost": [gh.get(s) for s in seeds], "alignment": [al.get(s) for s in seeds],
                  "T1": [r["T1_fails"] for r in rows[a]], "mono_domain": [r["mono_fails"] for r in rows[a]],
                  "gate": [gt.get(s) for s in seeds]}
        counts = {k: {"failing": int(sum(bool(x) for x in v if x is not None)), "evaluated": int(sum(x is not None for x in v)),
                      "failing_seeds": [s_ for s_, x in zip(seeds, v) if x]}        # RL-633: which seeds each check rejects
                  for k, v in checks.items()}
        for k, c in counts.items():
            c["flag_to_owner"] = bool(c["evaluated"] and c["failing"] / c["evaluated"] > FLAG_FRACTION)
        # a seed is eligible if it passes all five vetoes (VETOES); in --test runs (unconverged smoke fits, which the
        # post-processing does not evaluate) a check that was not evaluated does not exclude
        ok_of = lambda ks: [all((checks[k][i] is not True) if test else (checks[k][i] is False) for k in ks)
                            for i in range(len(seeds))]
        vetoes_ok = ok_of(VETOES)
        step1[str(a)] = {"converged": len(seeds), "fits_found": n_found[a], "counts": counts, "checks_per_seed": checks,
                         "passes_vetoes": vetoes_ok, "passes_four_vetoes_without_gate": ok_of(VETOES[:4]),
                         "aggregate_file": agg_path if g else None,
                         "within_fit_alignment_non_identity": int(sum(int(list(v) != sorted(v))
                                                                      for r in rows[a] for v in json.load(open(os.path.join(r["dir"], "aligned.json")))["perms"].values()))}
    rep["step1"] = step1
    # ---------------------------------------------------------------- pass 2 (entity-set tests)
    tests = {}
    for a in (1, 2):
        _G["cur"] = a
        with ctx.Pool(workers) as pool:
            tests[a] = dict(pool.map(seed_pass2, range(len(rows[a]))))
    print(f"pass 2 done ({time.time() - t0:.0f} s)", flush=True)
    # ---------------------------------------------------------------- step 2: landscape
    raw, step2, step3 = {}, {}, {}
    for a in (1, 2):
        _G["cur"] = a; n = len(rows[a]); seeds = [r["seed"] for r in rows[a]]
        pairs = list(itertools.combinations(range(n), 2))
        with ctx.Pool(workers) as pool:
            PR = dict(pool.map(pair_task, pairs, chunksize=20))
        MF = _G["mf"][a]
        Dm = np.zeros((n, n)); Am = np.full((n, n), np.nan); Dfac = {f: np.zeros((n, n)) for f in MF}
        for (i, j), v in PR.items():
            Dm[i, j] = Dm[j, i] = v["d"]; Am[i, j] = Am[j, i] = v["A"]
            for f in MF:
                Dfac[f][i, j] = Dfac[f][j, i] = v["d_facet"][f]
        loss = np.array([r["loss"] for r in rows[a]]); dloss = np.array([r["data_loss"] for r in rows[a]])
        order = list(np.argsort(loss, kind="stable"))
        centres, lab, sizes = clusters_summary(order, Dm)
        cl = [{"size": int(sizes[k]), "centre_seed": seeds[c], "seeds": [seeds[i] for i in order if lab[i] == k],
               "loss_range_pct": [float(100 * (loss[[i for i in order if lab[i] == k]].min() / loss.min() - 1)),
                                  float(100 * (loss[[i for i in order if lab[i] == k]].max() / loss.min() - 1))],
               "mean_A_within": float(np.nanmean([Am[i, j] for i, j in pairs if lab[i] == k and lab[j] == k])) if sizes[k] > 1 else None}
              for k, c in enumerate(centres)]
        modes = [k for k in range(len(centres)) if sizes[k] >= MIN_MODE]
        # against the main cluster's centre: forced matches per facet for every other centre
        main = int(np.argmax(sizes))
        for k, c in enumerate(centres):
            if k != main:
                key = (min(c, centres[main]), max(c, centres[main]))
                cl[k]["vs_main_centre"] = {f: {"min": PR[key]["purity"][f]["min"], "below": PR[key]["purity"][f]["below"]}
                                           for f in MF}
        # random-order sensitivity (revision 5)
        rng = np.random.default_rng(4040 + a)
        co_ref = np.array([[lab[i] == lab[j] for j in range(n)] for i in range(n)])
        sens = []
        for _ in range(N_ORDERS):
            o = list(rng.permutation(n)); _, lb, sz = clusters_summary(o, Dm)
            co = np.array([[lb[i] == lb[j] for j in range(n)] for i in range(n)])
            sens.append({"modes": int((sz >= MIN_MODE).sum()), "pairs_changed": float((co != co_ref)[np.triu_indices(n, 1)].mean())})
        lofo = {}
        for f in MF:
            D2 = np.zeros((n, n))
            for g_ in MF:
                if g_ != f:
                    D2 = np.maximum(D2, Dfac[g_])
            _, _, sz = clusters_summary(order, D2)
            lofo[f] = {"clusters": int(len(sz)), "sizes": sorted(sz.tolist(), reverse=True), "modes": int((sz >= MIN_MODE).sum())}
        cover = empirical_coverage(order, Dm)
        # cycle consistency
        trip = []
        rng = np.random.default_rng(4141 + a)
        for _ in range(N_TRIPLES if n >= 3 else 0):
            s, t, u = sorted(rng.choice(n, 3, replace=False))
            pst, ptu, psu = (np.array(PR[(s, t)]["perm"]), np.array(PR[(t, u)]["perm"]), np.array(PR[(s, u)]["perm"]))
            trip.append(float((ptu[pst] == psu).mean()))
        pv = list(PR.values())
        step2[str(a)] = {
            "agreement": {"A_model": qd([v["A"] for v in pv]), "B_model": qd([v["B"] for v in pv]),
                          "A_facet": {f: qd([v["A_facet"][f] for v in pv]) for f in pv[0]["A_facet"]},
                          "B_facet": {f: qd([v["B_facet"][f] for v in pv]) for f in pv[0]["B_facet"]}},
            "matching": {"normalised_purity_min_facet": {f: qd([v["purity"][f]["min"] for v in pv]) for f in MF},
                         "cosine_at_min": {f: qd([v["purity"][f]["cos"] for v in pv]) for f in MF},
                         "norm_ratio_at_min": {f: qd([v["purity"][f]["ratio"] for v in pv]) for f in MF},
                         "forced_share_of_pairs": {f: float(np.mean([v["purity"][f]["below"] > 0 for v in pv])) for f in MF},
                         "communities_below_per_pair": {f: float(np.mean([v["purity"][f]["below"] for v in pv])) for f in MF},
                         "mass_below_per_pair": {f: qd([v["purity"][f]["mass_below"] for v in pv]) for f in MF},
                         "zero_mass_pairs": int(sum(any(v["purity"][f]["zero"] for f in MF) for v in pv)),
                         "facet_holding_min": dict(Counter(min(MF, key=lambda f: v["purity"][f]["min"]) for v in pv)),
                         "own_equals_joint": {f: float(np.mean([v["own_equals_joint"][f] for v in pv])) for f in MF},
                         "cycle_consistency": qd(trip)},
            "distance": {"observed": qd([v["d"] for v in pv]), "null": qd([v["d_null"] for v in pv]),
                         "null_same_solution_share": float(np.mean([v["d_null"] <= THR for v in pv])),
                         "null_any_community_above_threshold": float(np.mean([max(max(v["purity_null"][f]["all"]) for f in MF) >= THR for v in pv])),
                         "same_solution_share": float(np.mean([v["d"] <= THR for v in pv]))},
            "clusters": cl, "modes": len(modes), "one_family": len(modes) <= 1,
            "outlier_groups": [c for c in cl if c["size"] < MIN_MODE],
            "random_order_sensitivity": {"modes": dict(Counter(s["modes"] for s in sens)),
                                         "pairs_changed": qd([s["pairs_changed"] for s in sens])},
            "leave_one_facet_out": lofo,
            "empirical_coverage": cover, "top_up_rule_fires": bool(cover < COVERAGE_TARGET)}
        # ------------------------------------------------------------ step 3: reported model
        vok = step1[str(a)]["passes_vetoes"]; gate = step1[str(a)]["checks_per_seed"]["gate"]
        msz = max(sizes); largest = [k for k in range(len(centres)) if sizes[k] == msz]

        failing_of = lambda i: [c for c in VETOES if step1[str(a)]["checks_per_seed"][c][i]]
        loss_rank = lambda i: int((loss < loss[i]).sum()) + 1

        def medoid(k):
            """Seeds of mode k ranked by mean A_adj with the other seeds of the mode; the first that passes the vetoes is
            chosen. Returns (chosen, its mean, seeds rejected before it, full ranking) — RL-633: the record shows whether the
            reported model was the first choice and which seeds the vetoes rejected."""
            mem = [i for i in range(n) if lab[i] == k]
            meanA = {i: float(np.nanmean([Am[i, j] for j in mem if j != i])) if len(mem) > 1 else float("nan") for i in mem}
            ranked = sorted(mem, key=lambda i: -meanA[i])
            chosen = next((i for i in ranked if vok[i]), None)
            ranking = [{"rank_in_mode": r + 1, "seed": seeds[i], "mean_A_in_mode": meanA[i], "loss_rank": loss_rank(i),
                        "passes_vetoes": bool(vok[i]), "failing_vetoes": failing_of(i), "chosen": i == chosen}
                       for r, i in enumerate(ranked)]
            skipped = [x for x in ranking if not x["passes_vetoes"]
                       and (chosen is None or x["rank_in_mode"] < ranked.index(chosen) + 1)]
            return chosen, (meanA[chosen] if chosen is not None else None), skipped, ranking
        meds = [medoid(k) for k in largest]
        # method-quality flag (RL-632): the seed with the highest mean agreement in the largest mode fails the stability gate,
        # or no seed of the largest mode passes the vetoes — a reason to review the method, not only to take the next seed
        tops = [max((i for i in range(n) if lab[i] == k), key=lambda i: np.nanmean([Am[i, j] for j in range(n)
                    if lab[j] == k and j != i]) if sizes[k] > 1 else 0) for k in largest]
        method_flag = {"top_seed_fails_gate": [bool(gate[t]) if gate[t] is not None else None for t in tops],
                       "no_eligible_seed_in_largest_mode": [m[0] is None for m in meds]}
        method_flag["to_owner"] = bool(any(x for x in method_flag["top_seed_fails_gate"] if x)
                                       or any(method_flag["no_eligible_seed_in_largest_mode"]))
        rep_i = meds[0][0] if len(largest) == 1 else None
        elig = [i for i in range(n) if vok[i]]
        low = min(elig, key=lambda i: loss[i]) if elig else None
        lowd = min(elig, key=lambda i: dloss[i]) if elig else None
        allmean = np.nanmean(Am, 1); med_all = int(np.nanargmax(allmean))
        sd_loss = float(loss.std(ddof=1))

        def describe(i):
            if i is None:
                return None
            return {"seed": seeds[i], "loss": float(loss[i]), "data_loss": float(dloss[i]),
                    "loss_rank": int((loss < loss[i]).sum()) + 1,
                    "loss_vs_median_pct": float(100 * (loss[i] / np.median(loss) - 1)),
                    "loss_vs_lowest_pct": float(100 * (loss[i] / loss.min() - 1)),
                    "mean_A_all": float(allmean[i]), "mean_A_percentile": float(100 * (allmean < allmean[i]).mean()),
                    "cluster_size": int(sizes[lab[i]]), "in_largest_mode": bool(sizes[lab[i]] == msz and msz >= MIN_MODE),
                    "passes_vetoes": bool(vok[i]), "passes_gate": None if gate[i] is None else (not gate[i])}
        # spec §3.5 (RL-637): if ≥ 2 modes, groups of seeds per mode — main mode first (the mode of the reported model,
        # else the first of the equal largest modes), then the others by size; each mode's medoid by the same rule as
        # the reported model (§4); its reference seed for entity measurements = the medoid, or, if no seed of the mode
        # passes the vetoes, the seed with the highest mean agreement in the mode (flagged)
        main_k = lab[rep_i] if rep_i is not None else largest[0]
        mode_ks = ([main_k] + sorted((k for k in modes if k != main_k), key=lambda k: (-sizes[k], k))) if main_k in modes else []
        groups, group_ref, other_modes = [], [], []
        within_mean = lambda idx: float(np.nanmean([Am[i, j] for i, j in itertools.combinations(idx, 2)])) if len(idx) > 1 else None
        if len(mode_ks) >= 2:
            for k in mode_ks:
                mem = [i for i in range(n) if lab[i] == k]
                ch, mA, skipped, ranking = medoid(k)
                top = max(mem, key=lambda i: np.nanmean([Am[i, j] for j in mem if j != i]) if len(mem) > 1 else 0)
                ref = ch if ch is not None else top
                name = f"mode_{seeds[centres[k]]}"
                groups.append((name, mem)); group_ref.append(ref)
                if k == main_k:
                    main_mem = mem
                    continue
                other_modes.append({
                    "mode": name, "centre_seed": seeds[centres[k]], "size": int(sizes[k]),
                    "seeds": [seeds[i] for i in mem], "medoid": describe(ch), "medoid_mean_A_in_mode": mA,
                    "reference_seed_for_entities": seeds[ref], "no_eligible_seed_in_mode": ch is None,
                    "first_choice_seed": ranking[0]["seed"] if ranking else None,
                    "medoid_is_first_choice": bool(ranking and ranking[0]["chosen"]), "rejected_before_choice": skipped,
                    "mode_ranking": ranking,
                    "medoid_vs_reported": None if (ch is None or rep_i is None) else
                        {"A_adj": float(Am[ch, rep_i]), "d": float(Dm[ch, rep_i])},
                    "A_adj_within_mode_mean": within_mean(mem), "A_adj_within_main_mode_mean": within_mean(main_mem),
                    "A_adj_between_mean": float(np.nanmean([Am[i, j] for i in mem for j in main_mem])),
                    "loss_vs_main_mode": by_modes(loss.tolist(), [("main", main_mem), ("mode", mem)], [True] * n)["mode_minus_main"]})
        step3[str(a)] = {
            "rule": "medoid of the largest mode among seeds passing the five vetoes (four of RL-622 + stability gate, "
                    "RL-632; O4, RL-627/630)",
            "method_quality_flag": method_flag,
            "equal_largest_modes": len(largest) > 1,
            "largest_cluster_size": int(msz), "largest_cluster_is_mode": bool(msz >= MIN_MODE),
            "reported_model": describe(rep_i),
            "medoids_of_tied_modes": [describe(m[0]) for m in meds] if len(largest) > 1 else None,
            "medoid_mean_A_in_mode": meds[0][1] if rep_i is not None else None,
            "skipped_for_vetoes": meds[0][2] if meds else None,
            "selection": [{"first_choice_seed": m[3][0]["seed"] if m[3] else None,
                           "reported_is_first_choice": bool(m[3] and m[3][0]["chosen"]),
                           "reported_rank_in_mode": next((x["rank_in_mode"] for x in m[3] if x["chosen"]), None),
                           "rejected_before_choice": m[2],
                           "vetoed_seeds_in_mode": [x["seed"] for x in m[3] if not x["passes_vetoes"]],
                           "mode_ranking": m[3]} for m in meds],
            "lowest_loss_overall": dict(describe(int(np.argmin(loss))), failing_vetoes=failing_of(int(np.argmin(loss)))),
            "lowest_loss_passing": describe(low),
            "lowest_data_loss_passing": describe(lowd),
            "lowest_loss_vs_reported": None if (low is None or rep_i is None) else {
                "loss_gap_pct_of_reported": float(100 * (loss[rep_i] - loss[low]) / loss[rep_i]),
                "loss_gap_in_seed_sd": float((loss[rep_i] - loss[low]) / sd_loss) if sd_loss > 0 else None,
                "A_adj_between": float(Am[rep_i, low]) if rep_i != low else 1.0},
            "medoid_all_seeds": describe(med_all),
            "training_loss": {"seed_sd": sd_loss, "range_pct_of_lowest": float(100 * (loss.max() / loss.min() - 1)),
                              "lowest_by_total_equals_lowest_by_data": bool(np.argmin(loss) == np.argmin(dloss))},
            "mode_groups": [{"mode": g[0], "seeds": [seeds[i] for i in g[1]], "reference_seed": seeds[r]}
                            for g, r in zip(groups, group_ref)] or None,
            "other_mode_medoids": other_modes or None}
        raw[a] = {"A_pairs": [v["A"] for v in pv], "d_pairs": [v["d"] for v in pv], "d_null_pairs": [v["d_null"] for v in pv],
                  "loss": loss.tolist(), "mean_agreement": allmean.tolist(), "reported": rep_i, "lowest_loss": low,
                  "Am": Am, "Dm": Dm, "seeds": seeds, "groups": groups or None, "group_ref": group_ref or None}
        print(f"approach {a}: landscape done ({time.time() - t0:.0f} s)", flush=True)
    rep["step2"] = step2; rep["step3"] = step3
    # ---------------------------------------------------------------- step 4: contents
    step4 = {}
    for a in (1, 2):
        R = rows[a]; T = tests[a]; ri = raw[a]["reported"]; ok = step1[str(a)]["passes_vetoes"]
        rels = sorted(R[0]["c_r"])
        jsh = [T[i]["journal_shaped"]["journal_shaped"] if T[i]["journal_shaped"] else 0 for i in range(len(R))]
        cnt = lambda v: {"all": int(sum(x > 0 for x in v)), "passing": int(sum(x > 0 for x, o in zip(v, ok) if o)),
                         "seeds_all": len(v), "seeds_passing": int(sum(ok))}
        e = {"seed_sets": "all = every converged seed; passing = seeds passing the five vetoes (RL-631/632)",
             "captured_share_c_r": {r: two([x["c_r"][r] for x in R], ok) for r in rels},
             "pull_share_p_r": {r: two([x["p_r"][r] for x in R], ok) for r in rels},
             "realised_share_s_r": {r: two([x["s_r"][r] for x in R], ok) for r in rels},
             "two_domain_communities": two([x["two_domain"] for x in R], ok),
             "offdiag_share": {r: two([x["offdiag_share"][r] for x in R], ok) for r in rels},
             "T1_min_margin": two([min(x["T1_margin"]) for x in R], ok),
             "genre_share_max": two([max(x["genre_share"]) for x in R], ok), "genre_share_corpus": R[0]["genre_share_corpus"],
             "journal_shaped_per_seed": two(jsh, ok), "seeds_with_journal_shaped": cnt(jsh)}
        # RL-645/648 (owner 2026-12-15: uniform model approved; "you can add the extra reporting"): per relational matrix,
        # (a) 1 − L_deg/L_unif, (b) 1 − L_fit/L_unif, (c) = (b) − (a) = (L_deg − L_fit)/L_unif; c_r = (c)/(1 − (a))
        e["uniform_model"] = {"note": "L_unif: every fitted cell = S / number of fitted cells (KL-optimal constant); (a) share of "
                                      "the uniform model's loss removed by the degree-only reference; (b) by the fit; (c) = (b) "
                                      "− (a), the further reduction from degree-only to fit in units of L_unif (an accounting "
                                      "along uniform → degree-only → fit, not a split of the fit)"}
        for r in rels:
            Lu, Ld = _G["unif_loss"][a][r], _G["ref_loss"][a][r]
            fb = [1 - x["rel_loss"][r] / Lu for x in R]
            e["uniform_model"][r] = {"L_uniform": Lu, "L_degree": Ld, "a_degree_vs_uniform": 1 - Ld / Lu,
                                     "b_fit_vs_uniform": two(fb, ok), "c_fit_beyond_degree": two([v - (1 - Ld / Lu) for v in fb], ok),
                                     "b_reported": None if ri is None else fb[ri]}
        if a == 2:
            tsh = [T[i]["team_shaped"]["team_shaped"] for i in range(len(R))]
            e["team_shaped_per_seed"] = two(tsh, ok); e["seeds_with_team_shaped"] = cnt(tsh)
            e["closure_ratio_article_article"] = two([x["closure_ratio"].get("article_article") for x in R], ok)
        def contents(i):
            x = R[i]
            return {"seed": x["seed"], "c_r": x["c_r"], "p_r": x["p_r"], "s_r": x["s_r"],
                    "community_mass": x["mass"],
                    "community_mass_mean_over_relations": np.mean([x["mass"][r] for r in rels], 0).tolist(),
                    "presence_semantic": x["presence_semantic"], "presence_social": x["presence_social"],
                    "two_domain": x["two_domain"], "offdiag_share": x["offdiag_share"],
                    "T1_margin": x["T1_margin"], "genre_share": x["genre_share"],
                    "journal_shaped": T[i]["journal_shaped"],
                    "team_shaped": T[i].get("team_shaped"), "closure_ratio": x["closure_ratio"]}
        if ri is not None:
            e["reported_model"] = contents(ri)
            e["RL444_contingency_to_owner"] = bool((T[ri]["journal_shaped"] or {}).get("journal_shaped", 0) > 0
                                                  or np.mean([v > 0 for v in jsh]) > FLAG_FRACTION)
        G = raw[a]["groups"]
        if G:
            # spec §3.5 (RL-637): every per-seed quantity within each mode, and each other mode minus the main mode
            vec = {f"{nm}/{r}": [x[key][r] for x in R] for key, nm in (("c_r", "captured_share_c_r"), ("p_r", "pull_share_p_r"),
                                                                       ("s_r", "realised_share_s_r")) for r in rels}
            vec.update({f"offdiag_share/{r}": [x["offdiag_share"][r] for x in R] for r in rels})
            vec.update(two_domain_communities=[x["two_domain"] for x in R], T1_min_margin=[min(x["T1_margin"]) for x in R],
                       genre_share_max=[max(x["genre_share"]) for x in R], journal_shaped_per_seed=jsh)
            if a == 2:
                vec["team_shaped_per_seed"] = [T[i]["team_shaped"]["team_shaped"] for i in range(len(R))]
                vec["closure_ratio_article_article"] = [x["closure_ratio"].get("article_article") for x in R]
            e["by_mode"] = {k: by_modes(v, G, ok) for k, v in vec.items()}
            e["by_mode_seeds_with_journal_shaped"] = {g: int(sum(jsh[i] > 0 for i in idx)) for g, idx in G}
            # the other modes' medoids (or reference seeds), described like the reported model
            e["other_mode_medoids"] = [dict(contents(i), mode=g[0]) for g, i in zip(G[1:], raw[a]["group_ref"][1:])]
        step4[str(a)] = e
    rep["step4"] = step4
    # ---------------------------------------------------------------- step 5: entity certainty
    step5 = {}
    os.makedirs(rds_out, exist_ok=True)
    for a in (1, 2):
        ri = raw[a]["reported"]
        if ri is None:
            step5[str(a)] = None; continue
        W = _G["W"][a]; UW = [x["unw"] for x in arrays[a]]; rds = _G["rds"][a]
        e = {}; save = {}; main_share_hist = {}
        for f in sorted(W[ri]):
            Pw, Pu = [], []
            for s in range(len(W)):
                p = own_perm(W[ri], W[s], f)
                Pw.append(W[s][f]["P"][:, p]); Pu.append(UW[s][f][:, p])
            Pw, Pu = np.stack(Pw), np.stack(Pu)
            pl = _G["placed"][a][f]
            ties = np.zeros(Pw.shape[1], int)
            for rd in rds.values():
                if rd.row_facet == f:
                    ties += np.bincount(rd.tie_row, minlength=len(ties))
                if rd.col_facet == f:
                    ties += np.bincount(rd.tie_col, minlength=len(ties))
            bands = band_index(ties)
            ent = {}
            ok = np.asarray(step1[str(a)]["passes_vetoes"], bool)
            subsets = {"all": np.arange(len(W))}
            if ok.sum() >= 2:
                subsets["passing"] = np.nonzero(ok)[0]          # RL-631: the same averages over the passing seeds only
            for name, Xf in (("weighted", Pw), ("unweighted", Pu)):
                ref = Xf[ri].argmax(1)                         # the reported model's main community per entity
                ent[name] = {}; keep = {}
                for sname, idx in subsets.items():
                    X = Xf[idx]
                    pbar = X.mean(0); se = X.std(0, ddof=1) / np.sqrt(X.shape[0])
                    main = (X.argmax(2) == ref[None, :]).mean(0)
                    keep[sname] = (pbar, se, main)
                    ent[name][sname] = {"seeds": int(len(idx)), "main_share": qd(main[pl]), "se_max": qd(se.max(1)[pl]),
                                        "pbar_largest": qd(pbar.max(1)[pl]),
                                        "by_band": {band_name(k): {"entities": int((pl & (bands == k)).sum()),
                                                                   "main_share": qd(main[pl & (bands == k)]),
                                                                   "se_max": qd(se.max(1)[pl & (bands == k)])}
                                                    for k in range(len(BANDS))}}
                    tag = "" if sname == "all" else "__passing"
                    save[f"{f}__{name}__pbar{tag}"] = pbar.astype(np.float32)
                    save[f"{f}__{name}__se{tag}"] = se.astype(np.float32)
                    save[f"{f}__{name}__main_share{tag}"] = main.astype(np.float32)
                if "passing" in keep:
                    (pa, sa, ma), (pp, _, mp) = keep["all"], keep["passing"]
                    ent[name]["difference"] = {
                        "main_share_mean_passing_minus_all": float(mp[pl].mean() - ma[pl].mean()) if pl.any() else None,
                        "pbar_largest_abs_change": qd(np.abs(pp - pa).max(1)[pl]),
                        "yardstick_se_max_all": qd(sa.max(1)[pl])}
                if name == "weighted":
                    main_share_hist[f] = keep["all"][2][pl].tolist()
            G, GR = raw[a]["groups"], raw[a]["group_ref"]
            if G:
                ent["by_mode"] = mode_entities(a, f, G, GR, ri, Pw, Pu, W, UW, pl, bands, save, raw)
            ent["entity_set_share"] = float(pl.mean()); ent["entities"] = int(len(pl))
            ent["placed_share"] = float(placed_rule[a][f].mean()) if f in placed_rule[a] else None
            e[f] = ent
        np.savez_compressed(os.path.join(rds_out, f"stage4_entity_certainty_a{a}.npz"), **save)
        e["_note"] = ("organisation placed share not comparable across approaches (RL-609); per-entity arrays on RDS: "
                      + os.path.join(rds_out, f"stage4_entity_certainty_a{a}.npz"))
        step5[str(a)] = e; raw[a]["main_share"] = main_share_hist
    rep["step5"] = step5
    print(f"step 5 done ({time.time() - t0:.0f} s)", flush=True)
    # ---------------------------------------------------------------- modes compared (RL-639/640; only with ≥ 2 modes)
    _G["UW"] = {a: [x["unw"] for x in arrays[a]] for a in (1, 2)}
    _G["top"] = {a: [x["top"] for x in arrays[a]] for a in (1, 2)}
    rep["modes_compared"] = {}
    for a in (1, 2):
        G, GR, ri = raw[a]["groups"], raw[a]["group_ref"], raw[a]["reported"]
        if ri is None:                       # equal largest modes: no reported model, the owner decides (step 3)
            rep["modes_compared"][str(a)] = None; continue
        if not G:                            # one family (RL-642): the within part only, over all converged seeds
            G, GR = [("all", list(range(len(rows[a]))))], [ri]
        rep["modes_compared"][str(a)] = (modes_compared(a, G, GR, ri, rows[a], raw[a]["seeds"], ctx, workers)
                                         if len(G[0][1]) >= 3 else None)
    print(f"modes compared done ({time.time() - t0:.0f} s)", flush=True)
    # ---------------------------------------------------------------- step 6: approaches side by side
    W1, W2 = _G["W"][1], _G["W"][2]
    shared = sorted(set(W1[0]) & set(W2[0])); common = [f for f in shared if f != "journal"]
    _G.update(x_shared=shared, x_common=common,
              x_placed={f: _G["placed"][1][f] & _G["placed"][2][f] for f in shared})
    xp = [(i, j) for i in range(len(W1)) for j in range(len(W2))]
    with ctx.Pool(workers) as pool:
        XR = dict(pool.map(cross_task, xp, chunksize=50))
    xv = list(XR.values())
    ok1 = np.asarray(step1["1"]["passes_vetoes"], bool); ok2 = np.asarray(step1["2"]["passes_vetoes"], bool)
    xok = [bool(ok1[i] and ok2[j]) for (i, j) in XR]           # RL-631: pairs of two passing seeds
    r1, r2 = raw[1]["reported"], raw[2]["reported"]
    within = {str(a): {f: step2[str(a)]["agreement"]["A_facet"][f] for f in common if f in step2[str(a)]["agreement"]["A_facet"]}
              for a in (1, 2)}
    rd_aa = _G["rds"][1]["author_article"]
    auth = {"all": author_readings(W1, W2, raw[1]["seeds"], raw[2]["seeds"], rd_aa, common, np.random.default_rng(4612), sd=True)}
    i1, i2 = np.nonzero(ok1)[0], np.nonzero(ok2)[0]
    if len(i1) >= 2 and len(i2) >= 1:
        auth["passing"] = author_readings([W1[i] for i in i1], [W2[j] for j in i2], [raw[1]["seeds"][i] for i in i1],
                                          [raw[2]["seeds"][j] for j in i2], rd_aa, common, np.random.default_rng(4612), sd=True)
    coh = {}
    for a in (1, 2):
        R = rows[a]; ri = raw[a]["reported"]; ok = step1[str(a)]["passes_vetoes"]
        names = sorted(R[0]["coherence"])
        # RL-649 (DECIDED, owner 2026-12-15: "i approve the proposed concept"): linked-minus-unlinked co-membership
        # difference L − M = uniform-null excess ÷ (1 − s), s = linked pairs ÷ all article pairs
        n_pairs = _G["n_art"] * (_G["n_art"] - 1) / 2
        lmm = lambda c_: c_["uniform"]["excess"] / (1 - c_["pairs"] / n_pairs)
        coh[str(a)] = {e: {"uniform_excess": two([x["coherence"][e]["uniform"]["excess"] for x in R], ok),
                           "degree_excess": two([x["coherence"][e]["degree"]["excess"] for x in R], ok),
                           "linked_minus_unlinked": two([lmm(x["coherence"][e]) for x in R], ok),
                           "reported_model": (dict(R[ri]["coherence"][e], linked_minus_unlinked=lmm(R[ri]["coherence"][e]),
                                                   linked_share_of_all_pairs=R[ri]["coherence"][e]["pairs"] / n_pairs)
                                              if ri is not None else None)} for e in names}
        coh[str(a)]["idea_correlation"] = {"seeds": two([x["idea"]["idea_corr_w"] for x in R], ok),
                                           "reported_model": R[ri]["idea"]["idea_corr_w"] if ri is not None else None}
        G = raw[a]["groups"]
        if G:       # spec §3.5 (RL-637): coherence within each mode and each other mode minus the main mode
            coh[str(a)]["by_mode"] = {e: {"uniform_excess": by_modes([x["coherence"][e]["uniform"]["excess"] for x in R], G, ok),
                                          "degree_excess": by_modes([x["coherence"][e]["degree"]["excess"] for x in R], G, ok),
                                          "linked_minus_unlinked": by_modes([lmm(x["coherence"][e]) for x in R], G, ok)}
                                      for e in names}
            coh[str(a)]["by_mode"]["idea_correlation"] = by_modes([x["idea"]["idea_corr_w"] for x in R], G, ok)
            coh[str(a)]["other_mode_medoids"] = [{"mode": g[0], "seed": R[i]["seed"], "coherence": R[i]["coherence"],
                                                  "idea_correlation": R[i]["idea"]["idea_corr_w"]}
                                                 for g, i in zip(G[1:], raw[a]["group_ref"][1:])]
    # spec §3.5 (RL-637): cross-approach agreement and derived person memberships per combination of modes
    by_mode_x = None
    G1, G2 = raw[1]["groups"], raw[2]["groups"]
    if G1 or G2:
        g1 = G1 or [("all", list(range(len(W1))))]; g2 = G2 or [("all", list(range(len(W2))))]
        by_mode_x = {"note": "pairs (approach-1 seed, approach-2 seed) with each seed in the named mode ('all' = the approach "
                             "has one mode); within-mode yardstick = model-level A_adj between seeds of that mode"}
        for l1, i1s in g1:
            for l2, i2s in g2:
                s1_, s2_ = set(i1s), set(i2s)
                sel = [v for (i, j), v in XR.items() if i in s1_ and j in s2_]
                key = f"a1_{l1}__a2_{l2}"
                by_mode_x[key] = {"pairs": len(sel), "A_model": qd([v["A"] for v in sel]), "B_model": qd([v["B"] for v in sel]),
                                  "A_facet": {f: qd([v["A_facet"][f] for v in sel]) for f in common},
                                  "A_with_journal_facet": {f: qd([v["A_with_journal_facet"][f] for v in sel]) for f in shared}}
                if (r1 in s1_) and (r2 in s2_):
                    by_mode_x[key]["holds_reported_pair"] = True
                gi = [r for g, r in zip(g1, raw[1]["group_ref"] or [None]) if g[0] == l1]
                gj = [r for g, r in zip(g2, raw[2]["group_ref"] or [None]) if g[0] == l2]
                if gi and gj and gi[0] is not None and gj[0] is not None:
                    by_mode_x[key]["reference_vs_reference"] = XR.get((gi[0], gj[0]))
                if len(i1s) >= 2:
                    by_mode_x[key]["derived_person_memberships"] = author_readings(
                        [W1[i] for i in i1s], [W2[j] for j in i2s], [raw[1]["seeds"][i] for i in i1s],
                        [raw[2]["seeds"][j] for j in i2s], rd_aa, common, np.random.default_rng(4612), sd=True)
        for a, G in ((1, G1), (2, G2)):
            if G:
                Am = raw[a]["Am"]
                by_mode_x[f"within_approach_{a}_A_model"] = {g: qd([Am[i, j] for i, j in itertools.combinations(idx, 2)])
                                                             for g, idx in G}
    rep["step6"] = {"shared_facets": shared, "matched_facets": common,
                    "agreement_reported_vs_reported": XR.get((r1, r2)) if (r1 is not None and r2 is not None) else None,
                    "agreement_all_cross_pairs": {"note": "all = every pair of converged seeds; passing = pairs of two seeds passing "
                                                          "the five vetoes; yardstick = SD over all pairs (RL-631/632)",
                                                  "A_model": two([v["A"] for v in xv], xok), "B_model": two([v["B"] for v in xv], xok),
                                                  "A_facet": {f: two([v["A_facet"][f] for v in xv], xok) for f in common},
                                                  "A_with_journal_facet": {f: two([v["A_with_journal_facet"][f] for v in xv], xok) for f in shared}},
                    "within_approach_yardstick_A_facet": within,
                    "derived_person_memberships": auth, "coherence": coh, "by_mode": by_mode_x,
                    "robustness_statements": "RL-618/619, restated unchanged in the report"}
    print(f"step 6 done ({time.time() - t0:.0f} s)", flush=True)
    rep["_status"]["seconds"] = time.time() - t0
    rep["_status"]["step7"] = "postponed (owner, O6, RL-626)"
    rep["_status"]["figures"] = graphs(rep, raw, out_dir)
    np.savez_compressed(os.path.join(out_dir, "stage4_pair_matrices.npz"),
                        **{f"a{a}_{k}": raw[a][k] for a in (1, 2) for k in ("Am", "Dm")},
                        **{f"a{a}_seeds": np.array(raw[a]["seeds"]) for a in (1, 2)})
    return rep


def _json_default(x):
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, (np.bool_,)):
        return bool(x)
    return str(x)


def _f(x, spec=".2f"):
    return "n/a" if x is None else format(x, spec)


def summary_lines(rep):
    L = [f"stage-4 analysis — {rep['_status']['stage']} — fits {rep['_status']['fits_found']} converged {rep['_status']['converged']}"]
    for a in ("1", "2"):
        s1, s2, s3 = rep["step1"][a], rep["step2"][a], rep["step3"][a]
        L.append(f"== approach {a}")
        L.append("  step 1 checks (failing / evaluated, flag): " + "; ".join(
            f"{k} {v['failing']}/{v['evaluated']}{' FLAG' if v['flag_to_owner'] else ''}" for k, v in s1["counts"].items())
            + f"; within-fit alignment non-identity permutations {s1['within_fit_alignment_non_identity']}")
        ag = s2["agreement"]["A_model"]; d = s2["distance"]
        L.append(f"  step 2 A_adj model median {ag['q50']:.3f} (5–95 % {ag['q5']:.3f}–{ag['q95']:.3f}); same-solution share "
                 f"{d['same_solution_share']:.3f}; null same-solution share {d['null_same_solution_share']:.3f}; clusters "
                 f"{[c['size'] for c in s2['clusters']]}; modes {s2['modes']}; empirical coverage {s2['empirical_coverage']:.2f}"
                 f"{' TOP-UP RULE FIRES' if s2['top_up_rule_fires'] else ''}")
        rm = s3["reported_model"]
        for sel in s3["selection"]:
            L.append("  step 3 selection: " + ("reported model is the first choice of the largest mode"
                     if sel["reported_is_first_choice"] else
                     f"reported model is NOT the first choice (rank {sel['reported_rank_in_mode']} in the mode); rejected "
                     "before it: " + ", ".join(f"seed {x['seed']} ({'/'.join(x['failing_vetoes'])})"
                                               for x in sel["rejected_before_choice"]))
                     + f"; seeds of the mode failing a veto: {len(sel['vetoed_seeds_in_mode'])}")
        lo = s3["lowest_loss_overall"]
        L.append(f"  step 3 lowest-loss seed overall: {lo['seed']}" + (f" (vetoed: {'/'.join(lo['failing_vetoes'])})"
                 if lo["failing_vetoes"] else " (passes the vetoes)"))
        L.append(f"  step 3 reported model: {rm['seed'] if rm else None}" + (f" (loss rank {rm['loss_rank']}, +{rm['loss_vs_lowest_pct']:.3f} % "
                 f"over the lowest, mean A_adj {rm['mean_A_all']:.3f})" if rm else "") +
                 f"; lowest-loss passing seed {s3['lowest_loss_passing']['seed'] if s3['lowest_loss_passing'] else None}"
                 + ("; EQUAL LARGEST MODES — owner decides" if s3["equal_largest_modes"] else "")
                 + ("; METHOD-QUALITY FLAG (top seed of the largest mode fails the gate, or no eligible seed) — owner"
                    if s3["method_quality_flag"]["to_owner"] else ""))
        for om in s3.get("other_mode_medoids") or []:
            md_ = om["medoid"]; lv = om["loss_vs_main_mode"]["all"]
            L.append(f"  step 3 other mode {om['mode']} ({om['size']} seeds): medoid "
                     + (f"seed {md_['seed']} (loss rank {md_['loss_rank']}" + (f", A_adj with reported {om['medoid_vs_reported']['A_adj']:.3f}, "
                        f"d {om['medoid_vs_reported']['d']:.3f}" if om["medoid_vs_reported"] else "") + ")"
                        if md_ else f"NONE ELIGIBLE (reference seed {om['reference_seed_for_entities']})")
                     + (f"; A_adj within {om['A_adj_within_mode_mean']:.3f}" if om["A_adj_within_mode_mean"] is not None else "")
                     + f", within main {om['A_adj_within_main_mode_mean']:.3f}, between {om['A_adj_between_mean']:.3f}"
                     + (f"; loss minus main mode {lv['difference']:.3f} ({_f(lv['difference_in_seed_sd'])} seed SD, "
                        f"{_f(lv['difference_in_se'])} SE)" if lv else ""))
        um = rep["step4"][a].get("uniform_model")                                             # RL-648
        if um:
            L.append("  step 4 uniform model, (a) degree-only / (b) fit / (c) fit beyond degree-only, share of L_unif: " + "; ".join(
                f"{r} {v['a_degree_vs_uniform']:.3f}/{v['b_fit_vs_uniform']['all']['mean']:.3f}/{v['c_fit_beyond_degree']['all']['mean']:+.3f}"
                for r, v in um.items() if r != "note"))
        bm = rep["step4"][a].get("by_mode")
        if bm:
            big = []
            for q, v in bm.items():
                for k_, x in v.items():
                    if k_.endswith("_minus_" + rep["step3"][a]["mode_groups"][0]["mode"]) and x and x.get("all") \
                            and x["all"]["difference_in_se"] is not None:
                        big.append((abs(x["all"]["difference_in_se"]), q, k_, x["all"]))
            if big:
                m = max(big)
                L.append(f"  step 4 by mode: largest |difference| {m[1]} ({m[2]}): {m[3]['difference']:+.4f} = "
                         f"{_f(m[3]['difference_in_se'])} SE, {_f(m[3]['difference_in_seed_sd'])} main-mode seed SD")
        s5 = rep["step5"].get(a) or {}
        parts = []
        for f, v in s5.items():
            if isinstance(v, dict) and v.get("by_mode"):
                for k_, x in v["by_mode"]["weighted"].items():
                    if "_minus_" in k_:
                        yq = (x["yardstick"]["main_community_differs_share"] or {}).get("q95")
                        parts.append(f"{f} {x['main_community_differs_share']:.2f}" + (f" (draws q95 {yq:.2f})" if yq is not None else ""))
        if parts:
            L.append("  step 5 by mode: share of entities whose main community of p̄ differs between modes — " + "; ".join(parts))
        mc_ = (rep.get("modes_compared") or {}).get(a)
        if mc_:                                                                                 # RL-642
            L.append(f"  within {mc_['main_mode']} (reported vs {mc_['within_main_mode']['pairs']} seeds): main community differs "
                     f"by sharpness {SHARP_LABELS[0]} … {SHARP_LABELS[-1]} — " + "; ".join(
                         f"{f} " + "/".join(_f(s["main_differs"] and s["main_differs"]["mean"]) for s in S_)
                         for f, S_ in mc_["within_main_mode"]["sharpness"].items()))
        for om in (mc_ or {}).get("other_modes", []):                                           # RL-639/640
            mp = om["medoid_comparison"]; am = mp["A_adj_model"]
            L.append(f"  modes compared {om['mode']}: seed {mp['reference_seed_other_mode']} vs reported — A_adj model "
                     f"{am['value']:.3f} (main-mode min {_f(am['main_mode_min'], '.3f')}); main community differs "
                     + "; ".join(f"{f} {v['main_differs']['value']:.2f} (main-mode max {_f(v['main_differs']['main_mode_max'])})"
                                 for f, v in mp["facet"].items()))
            L.append("    correlation of tie co-membership (main-mode min): " + "; ".join(
                f"{n} {_f(v['correlation_of_tie_comembership']['value'])} ({_f(v['correlation_of_tie_comembership']['main_mode_min'])})"
                for n, v in mp["tie"].items()))
            top_bin = []
            for f, S_ in om["sharpness"].items():
                ex = S_[-1]["main_differs_excess"]
                if ex:
                    top_bin.append(f"{f} {ex['difference']:+.2f} ({_f(ex['in_seed_sd'], '.1f')} SD)")
            L.append(f"    sharpness {SHARP_LABELS[-1]}: main community differs, between minus within main mode — " + "; ".join(top_bin))
        diffs = []
        def walk(x, path):
            if isinstance(x, dict):
                if "difference_in_seed_sd" in x and x["difference_in_seed_sd"] is not None:
                    diffs.append((abs(x["difference_in_seed_sd"]), path))
                for k, v in x.items():
                    if k not in ("by_mode", "other_mode_medoids", "by_mode_seeds_with_journal_shaped"):   # RL-637 blocks
                        walk(v, path + "/" + str(k))
        walk(rep["step4"][a], "step4")
        if diffs:
            m = max(diffs)
            L.append(f"  step 4: passing vs all seeds — largest |difference of means| = {m[0]:.2f} seed SD ({m[1]})")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=ROOT); ap.add_argument("--stage", default=STAGE)
    ap.add_argument("--out-dir", default="fit/results/stage4"); ap.add_argument("--rds-out", default=None)
    ap.add_argument("--workers", type=int, default=8); ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    rds_out = a.rds_out or os.path.join(a.root, a.stage, "_analysis")
    rep = run(a.root, a.stage, a.out_dir, rds_out, a.workers, test=a.test)
    json.dump(rep, open(os.path.join(a.out_dir, "stage4_analysis.json"), "w"), indent=1, default=_json_default)
    lines = summary_lines(rep)
    open(os.path.join(a.out_dir, "stage4_analysis.log"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
