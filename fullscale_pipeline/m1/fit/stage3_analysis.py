# Stage 3 — analysis of the pre-registered comparisons 3a–3d (ticket 107). Specification:
# plans/ticket107_layer2/stage3_analysis_spec.md (revision 3, O1–O9 decided, RL-491–494; owner 2026-12-04: "O2 I approve,
# please write the analysis code"). Written before any stage-3 fit is read.
#
# Fits (spec Table 1), per approach a ∈ {1, 2} and K ∈ {4, 6}, r*(K) = 0.3, 10 hold-out groups × 5 seeds per arm:
#   J2 (main setting: binary journals, W1, A0, with article×article; stage-2 fits), J2_A1 (3b), J2_N (3c, approach 2 only),
#   J2_s065 and J1_s065 (3d), J1 (3d reference; K 4: the D1 re-check fits in stage2_recheck; K 6: stage3_K6).
# Conventions (spec §1):
#   C1 every reading is averaged over the converged seeds of a hold-out group; differences are formed within the group;
#      SE over the groups (G − 1 df); the reference's seed SD is reported beside.
#   C2 S = semantic-equal held-out existence (within-class AP, mean of child×article and child×parent); gain G = S − S⁰,
#      S⁰ = the degree-only reference (tie weights) on the same hidden cells.
#   C3–C5 Δ_g = arm − reference; 95 % interval Δ̄ ± t(0.975, G − 1) SE; classes: better (interval > 0 and Δ̄ ≥ δ),
#      worse (mirror), equivalent (Δ̄ ± t(0.95, G − 1) SE inside ±δ), inconclusive; δ = 10 % of the reference's mean gain;
#      classes at 5 % and 20 % reported. Uncorrected intervals (O7: no correction across comparisons).
#   C6 membership change = D1-M2 (Track A on articles, chance-adjusted, communities matched over the facets both fits have
#      without journals, RL-410 (b)); article set = articles covered (coverage ≥ 0.5, RL-345) on average over the fits of
#      the two arms in the group (RL-410 (a)); pairs of fits with different seeds only, labels swapped within seed pairs,
#      9,999 shuffles (the paired-seed rule for every comparison from stage 2 on, RL-440); "changed" = p < 0.05 and
#      drop (W̄ − C̄)/W̄ ≥ 5 % (10 % reported).
#   C7 count rule: Δ̄ = extra flagged communities per fit (arm − reference, mean over groups), within-group permutation of
#      the arm labels (all relabellings per group, 9,999 random combinations), one-sided; the verdict needs p < 0.05 and
#      |Δ̄| ≥ 0.2 in the tested direction (0.5 reported); detection limit reported.
#   C10 stability gate per arm (Track A/B against chance, coverage set of the arm's own seeds, as fit/aggregate.py),
#      counting rule at 0.2.
# Comparisons:
#   3a approach 2 vs approach 1 at J2 (spec §2): M1 class with δ = 10 % of the mean of both approaches' gains (O1);
#      M2 = C6 between the approaches (Track A with journals in the matching reported beside); M3 = coverage per facet
#      (share of covered entities; per-entity coverage approach 2 − approach 1 by tie-count band of the relations both
#      approaches share, O9; placed share beside); M4 = author memberships: tie-weighted mean of approach 2's article
#      memberships (O8; unweighted beside) against the person's fitted membership in approach 1, 1 − JS, cross-approach
#      pairs with different seeds; yardsticks within approach 1 (fitted vs derived from its own articles) and approach-1
#      seed pairs; chance (derived memberships shuffled over persons) beside. Only counts and means leave RDS.
#      Reading: spec Table 2. Text check deferred (O5).
#   3b A1 vs A0 per approach (spec §3, Table 3): B1 c_cp read both ways (O3): (a) interval > 0 and Δ̄ ≥ 10 % of A0's c_cp,
#      (b) interval > 0, disagreement flagged; B2 c_ca non-inferior (Δ̄ − t(0.95) SE > −10 % of A0's c_ca, O2);
#      B3 two-domain communities (presence ≥ 0.5 in both domains) not fewer under C7 (O4); B4 S non-inferior
#      (margin 10 % of A0's gain, O2); B5 deferred. Equivalence and "better beyond δ" reported beside B2 and B4; every
#      criterion's verdict reported and each failing one flagged.
#   3c W (J2) vs N (J2_N), approach 2 (spec §4): M1 classes adds information / misleads / redundant / inconclusive with
#      δ = 10 % of N's gain; article×affiliation gain beside; M2 = C6; M3 team-shaped communities (co-author groups =
#      connected components of the build's article×article; s_k = largest group share of community k's article
#      membership over all covered articles; 999 shuffles of group labels among the tied covered articles; groups with
#      ≥ 2 covered articles, as D1-M4's journals; p < 0.05 and s_k ≥ 0.25); "W has more" under C7 (0.2, O6); Table 4
#      action; c_r of article×article.
#   3d (spec §5, Table 5): D-a J2_s065 vs J2, D-b J1_s065 vs J1, D-c J2_s065 vs J1_s065 (journal problem = D1-M4 "more"
#      and C6 "changed") beside J2 vs J1 at W1, D-d approach 2 vs approach 1 at J2_s065 and at J1_s065 (3a's M1 and M2).
#      Flags only.
# Also reported: c_r, realised and pull shares (D1-M3), idea coherence (d1_extra) and people coherence (co-membership
# excess of article pairs sharing a social entity of the approach's full data; for arms without a matrix — N, J1 — the
# entity pairs still come from the full data, so the reading says whether the arm groups those articles unseen).
#
# Usage (fullscale_pipeline/m1, PYTHONPATH=.):
#   python -m fit.stage3_analysis --K 4 --workers 16 --out fit/results/stage3/stage3_analysis_K4.json
#   (the Markdown tables are written next to the JSON; --allow-incomplete runs on whatever fits exist)
import os
os.environ.setdefault("M1_ALIGNED", "0")      # every reading here is free of the community numbering
import argparse, itertools, json, math
from collections import defaultdict
import numpy as np
import scipy.sparse as sp
from scipy import stats

from . import d1_analysis as A
from .stage3 import R_STAR

ROOT = A.ROOT
STAGES = {4: "stage2_K4+stage3+stage2_recheck", 6: "stage2+stage3_K6"}
ARMS = {1: ("J2", "J2_A1", "J2_s065", "J1_s065", "J1"), 2: ("J2", "J2_A1", "J2_N", "J2_s065", "J1_s065", "J1")}
WITHIN_FAMS = (("J2", "J2_A1"), ("J2", "J2_N"), ("J2", "J2_s065"), ("J1", "J1_s065"), ("J1_s065", "J2_s065"), ("J1", "J2"))
JOURNAL_FAMS = {("J2", "J2_s065"), ("J1_s065", "J2_s065"), ("J1", "J2")}
TEAM_FAMS = {("J2", "J2_N")}
CROSS_ARMS = ("J2", "J2_s065", "J1_s065")
DELTA_SHARE, DELTA_REPORTED = 0.10, (0.05, 0.20)
M2_MIN, M2_REPORTED = 0.05, 0.10
COUNT_MIN, COUNT_REPORTED = 0.2, 0.5
ALPHA = 0.05
PRESENT = 0.5
COVERAGE_C = 0.5
N_COMM_SHUFFLES = 999
BANDS = ((1, 1), (2, 3), (4, 7), (8, None))
SHARED_RELATIONS = {"article": ("child_article", "article_journal"), "child": ("parent_child", "child_article"),
                    "parent": ("parent_child",), "journal": ("article_journal",), "organisation": ()}
SEM = A.SEM
AFFIL, PEOPLE = A.AFFIL, A.PEOPLE
CLASS_NAMES = {
    "arm": {"adds information": "arm better", "misleads": "arm worse", "redundant": "equivalent",
            "inconclusive": "inconclusive"},
    "approach": {"adds information": "approach 2 better", "misleads": "approach 1 better", "redundant": "equivalent",
                 "inconclusive": "inconclusive"},
    "L2.4": {c: c for c in ("adds information", "misleads", "redundant", "inconclusive")}}


# =============================================================================================== pure statistics
def tcrit(G):
    """t quantiles for a 95 % two-sided interval and a 5 % one-sided bound with G − 1 df (G = 10: 2.262, 1.833)."""
    return float(stats.t.ppf(0.975, G - 1)), float(stats.t.ppf(0.95, G - 1))


def compare(ref, arm, delta, names="arm", ref_seed_sd=None, scale=None):
    """C3–C5 and C8 for one comparison. ref, arm: {group: mean over the group's converged seeds}. Δ_g = arm − ref.
    Returns the class (names: 'arm', 'approach' or 'L2.4'), the classes at 5 % and 20 %, the non-inferiority verdict
    (Δ̄ − t(0.95) SE > −δ), the equivalence verdict (Δ̄ ± t(0.95) SE inside ±δ), 'better beyond δ' (95 % interval > 0 and
    Δ̄ ≥ δ), and the effect size as a value, as % of `scale` (default: the reference's mean) and in SE units."""
    G = sorted(set(ref) & set(arm))
    if len(G) < 3 or delta is None:
        return {"groups": len(G), "class": "inconclusive", "reason": "fewer than 3 groups or no margin"}
    d = np.array([arm[g] - ref[g] for g in G], float)
    m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(len(G)))
    t95, t90 = tcrit(len(G))
    c, ci95, ci90 = A.classify(m, se, t95, t90, delta)
    nm = CLASS_NAMES[names]
    rm = float(np.mean([ref[g] for g in G])); am = float(np.mean([arm[g] for g in G]))
    sc = rm if scale is None else scale
    return {"groups": len(G), "ref_mean": rm, "arm_mean": am, "mean": m, "se": se, "ci95": [float(x) for x in ci95],
            "ci90": [float(x) for x in ci90], "delta": float(delta), "class": nm[c],
            "class_at": {f"{f:g}": nm[A.classify(m, se, t95, t90, f / DELTA_SHARE * delta)[0]] for f in DELTA_REPORTED},
            "non_inferior": bool(m - t90 * se > -delta), "equivalent": bool(ci90[0] > -delta and ci90[1] < delta),
            "interval_above_0": bool(ci95[0] > 0), "better_beyond_delta": bool(ci95[0] > 0 and m >= delta),
            "pct_of_scale": float(100 * m / sc) if sc else None, "scale": float(sc) if sc is not None else None,
            "se_units": float(m / se) if se > 0 else None, "ref_seed_sd": ref_seed_sd,
            "groups_arm_higher": int((d > 0).sum()), "per_group": {str(g): float(x) for g, x in zip(G, d)}}


def mean_se(vals):
    v = np.asarray([x for x in vals if x is not None and np.isfinite(x)], float)
    if not len(v):
        return {"mean": None, "se": None, "n": 0}
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else None, "n": int(len(v))}


def count_compare(per_group, alternative, minimum=COUNT_MIN, seed=0, reported=COUNT_REPORTED):
    """C7 arm comparison. per_group: {group: (reference fits' values, arm fits' values)}. Δ̄ = mean over groups of
    (mean arm − mean reference); within-group relabelling of the fits (all splits enumerated per group, 9,999 random
    combinations across groups; d1_analysis.perm_test), one-sided ('greater': the arm has more; 'less': fewer).
    Verdict: p < 0.05 and Δ̄ ≥ minimum ('greater') or Δ̄ ≤ −minimum ('less')."""
    stats_g, d_g, var_g = [], {}, []
    for g, (ca, cb) in sorted(per_group.items()):
        if len(ca) < 2 or len(cb) < 2:
            continue
        d_g[g] = float(np.mean(cb) - np.mean(ca))
        var_g.append(np.var(cb, ddof=1) / len(cb) + np.var(ca, ddof=1) / len(ca))
        stats_g.append(A.label_stats_diff(ca, cb))
    if len(d_g) < 2:
        return None
    obs = float(np.mean(list(d_g.values())))
    p, null = A.perm_test(stats_g, obs, alternative, seed=seed)
    sgn = 1.0 if alternative == "greater" else -1.0
    ok = lambda mn: bool(p < ALPHA and sgn * obs >= mn)
    return {"delta_bar": obs, "se": float(np.std(list(d_g.values()), ddof=1) / math.sqrt(len(d_g))), "p": p, "null": null,
            "groups": len(d_g), "alternative": alternative, "minimum": minimum, "verdict": ok(minimum),
            f"verdict_at_{reported:g}": ok(reported), "per_group": {str(g): v for g, v in d_g.items()},
            "detection_limit": A.detection_limit(float(np.sum(var_g)) / len(var_g) ** 2),
            "reference_mean": float(np.mean([np.mean(per_group[g][0]) for g in d_g])),
            "arm_mean": float(np.mean([np.mean(per_group[g][1]) for g in d_g]))}


def team_shaped(P, lab, rng, n_sh=N_COMM_SHUFFLES):
    """3c M3 per fit. P: covered articles × K weighted memberships; lab: co-author group per article (−1 = no
    article×article tie). s_k = largest share of community k's article membership mass (over ALL covered articles) held
    by one group with ≥ 2 covered articles; null: group labels shuffled among the tied covered articles (group sizes
    kept); team-shaped if p_k < 0.05 and s_k ≥ 0.25."""
    n, K = P.shape
    tied = np.nonzero(lab >= 0)[0]
    colmass = np.maximum(P.sum(0), 1e-300)
    if len(tied) < 2:
        return {"team_shaped": 0, "associated": 0, "mass_in_shaped": 0.0, "s_k_max": 0.0, "shaped_detail": [],
                "tied_articles": int(len(tied)), "groups_ge2": 0}
    _, lt = np.unique(lab[tied], return_inverse=True); H = int(lt.max()) + 1
    ok = np.bincount(lt, minlength=H) >= 2
    Pt = P[tied]

    def shares(l):
        return np.asarray(sp.csr_matrix((np.ones(len(l)), (l, np.arange(len(l)))), shape=(H, len(l))) @ Pt) / colmass
    S = np.where(ok[:, None], shares(lt), -1.0)
    real, arg = S.max(0), S.argmax(0)
    ge = np.zeros(K)
    for _ in range(n_sh):
        ge += np.where(ok[:, None], shares(rng.permutation(lt)), -1.0).max(0) >= real
    p = (1 + ge) / (1 + n_sh)
    shaped = (p < ALPHA) & (real >= 0.25)
    sizes = np.bincount(lt, minlength=H)
    return {"team_shaped": int(shaped.sum()), "associated": int(((p < ALPHA) & (real < 0.25)).sum()),
            "mass_in_shaped": float(P[:, shaped].sum() / n), "s_k_max": float(real.max()),
            "tied_articles": int(len(tied)), "groups_ge2": int(ok.sum()),
            "shaped_detail": [{"k": int(k), "s_k": float(real[k]), "group_articles": int(sizes[arg[k]]),
                               "size": float(P[:, k].sum() / n), "p": float(p[k])} for k in np.nonzero(shaped)[0]]}


def band_index(ties):
    """Tie-count band of each entity (spec §2 M3): 0 = 1 tie, 1 = 2–3, 2 = 4–7, 3 = 8+, −1 = no tie."""
    t = np.asarray(ties)
    out = np.full(len(t), -1)
    for b, (lo, hi) in enumerate(BANDS):
        out[(t >= lo) & ((t <= hi) if hi is not None else True)] = b
    return out


def band_name(b):
    lo, hi = BANDS[b]
    return f"{lo}" if hi == lo else (f"{lo}+" if hi is None else f"{lo}–{hi}")


def derived_membership(X, P):
    """Rows of X (persons × articles, tie values or 0/1) times article memberships P, rows normalised to sum 1:
    m̃_a = Σ_i x_ai m_i ÷ Σ_i x_ai (spec §2 M4, O8)."""
    D = np.asarray(X @ P)
    return D / np.maximum(D.sum(1, keepdims=True), 1e-300)


def agreement(P, Q):
    """1 − mean Jensen–Shannon distance (natural log) over rows (Track A's per-entity agreement, measures.track_pair)."""
    from . import measures as M
    return float(1 - M._js_distance_e(P, Q).mean()) if len(P) else float("nan")


def reading_3a(m1_class, changed):
    """Spec Table 2 (L2.5 Part 4); the ranking is always the owner's."""
    if m1_class in ("approach 1 better", "approach 2 better"):
        return f"lead with {m1_class.split(' better')[0]}; the other as robustness"
    if m1_class == "equivalent":
        return ("report both; M3 (text check deferred) informs the owner's choice of which leads" if changed else
                "representation does not matter; choose by research aim (author memberships vs parsimony)")
    return "report both, no ranking"


def action_3c(m1_class, more, changed):
    """Spec Table 4 (L2.4); M2 qualifies every row."""
    if m1_class == "adds information":
        a = "keep article×article; team-shaped communities, if any, reported as a finding (checked against N)"
    elif m1_class == "misleads":
        a = "fallback: article×article becomes a regulariser instead of a fitted relation"
    elif m1_class == "redundant":
        a = ("the owner decides (text check deferred); default keep" if more else "keep; reported as redundant")
    else:
        a = "default keep; more seeds only on the owner's request"
    if changed is False:
        a += " — memberships did not change between W and N: the matrix has little effect whatever its class"
    return a


def a1_verdict(criteria):
    """Spec Table 3: all criteria must hold (B5 deferred). criteria: {name: True / False / None}. Returns the verdict
    under B1 (a) and under B1 (b), and the failing criteria (each flagged, owner 2026-12-04)."""
    out = {}
    for b1 in ("B1a", "B1b"):
        names = [b1, "B2", "B3", "B4"]
        vals = [criteria.get(n) for n in names]
        if any(v is None for v in vals):
            out[f"with_{b1}"] = "incomplete: " + ", ".join(n for n, v in zip(names, vals) if v is None)
        elif all(vals):
            out[f"with_{b1}"] = "B1–B4 met, text check pending"
        else:
            out[f"with_{b1}"] = "not met: " + ", ".join(n for n, v in zip(names, vals) if not v)
    out["failing"] = [n for n, v in criteria.items() if v is False]
    out["B1_readings_disagree"] = (criteria.get("B1a") is not None and criteria.get("B1b") is not None
                                   and criteria["B1a"] != criteria["B1b"])
    return out


# ======================================================================================== per-fit readings
def presence_readings(meas):
    """Two-domain communities (presence ≥ 0.5 in both domains, domain presence = mean over the domain's relations) and
    the continuous reading: mean over communities of min(semantic, social presence)."""
    dp = meas.get("domain_presence") or {}
    if "semantic" not in dp or "social" not in dp:
        return None
    s, o = np.asarray(dp["semantic"]["mean"], float), np.asarray(dp["social"]["mean"], float)
    return {"two_domain": int(((s >= PRESENT) & (o >= PRESENT)).sum()), "min_mean": float(np.minimum(s, o).mean())}


def coherence(P, masks):
    """People coherence: per social entity type, mean co-membership Σ_k p_ik p_jk of article pairs sharing an entity
    minus the mean over all article pairs (swap_link_measure.one's model_excess, without the n × n matrix)."""
    n = len(P); s = P.sum(0)
    allm = float((s @ s - (P * P).sum()) / (n * (n - 1)))
    return {name: float((P[r] * P[c]).sum(1).mean() - allm) if len(r) else None for name, (r, c) in masks.items()}


def pair_readings(w1, w2, facets, placed, keep, live, rng, extra=None):
    """D1-M2 readings of one fit pair (d1_analysis.unit's block): Track A / B per facet and model, chance-adjusted
    against fit 2 with its rows shuffled; co-membership agreement on articles. extra: (facets, placed) of a second
    matching reported beside (3a: with journals)."""
    from . import measures as M
    a = {f: w1[f] for f in facets}; b = {f: w2[f] for f in facets}
    bs = M._shuffled(b, rng)
    real = M.track_pair(a, b, placed, facets); ch = M.track_pair(a, bs, placed, facets)
    adj = lambda r, c: (r - c) / (1 - c) if c < 1 else float("nan")
    Ps = {f: a[f]["P"] for f in facets}
    cr = A._comem(Ps, {f: b[f]["P"] for f in facets}, live)
    cc = A._comem(Ps, {f: bs[f]["P"] for f in facets}, live)
    r2, r2c = float(np.nanmean(cr[keep])), float(np.nanmean(cc[keep]))
    out = {"A_article": adj(real["A"]["article"], ch["A"]["article"]), "B_article": adj(real["B"]["article"], ch["B"]["article"]),
           "A_model": adj(real["A_model"], ch["A_model"]), "B_model": adj(real["B_model"], ch["B_model"]),
           "R2_article": adj(r2, r2c), "A_article_raw": real["A"]["article"], "A_article_chance": ch["A"]["article"]}
    for f in facets:
        if f != "article":
            out[f"A_{f}"] = adj(real["A"][f], ch["A"][f])
    if extra:
        fx, px = extra
        a2 = {f: w1[f] for f in fx}; b2 = {f: w2[f] for f in fx}
        rx = M.track_pair(a2, b2, px, fx); cx = M.track_pair(a2, M._shuffled(b2, rng), px, fx)
        out["A_article_with_journal"] = adj(rx["A"]["article"], cx["A"]["article"])
    return out


# ============================================================================================ per unit (parallel)
_G = {}


def _live(rds, wm, facets):
    """Entities with ≥ 1 visible tie in a relation whose two facets are both matched on (d1_analysis.unit's 'live')."""
    live = {f: np.zeros(len(wm[f]["P"]), bool) for f in facets}
    for rd in rds:
        if rd.row_facet in live and rd.col_facet in live:
            live[rd.row_facet][rd.tie_row] = True; live[rd.col_facet][rd.tie_col] = True
    return live


def _load(fits):
    from . import measures as M
    from .aggregate import load_UZ, _rds_of
    ids = [os.path.basename(f["dir"]) for _, f in fits]
    rels = [{r: tuple(v) for r, v in f["result"]["relations"].items()} for _, f in fits]
    UZ = [load_UZ(f["dir"]) for _, f in fits]
    rdss = [_rds_of(f["job"]) for _, f in fits]
    wms = [M.weighted_memberships(U, Z, rel) for (U, Z), rel in zip(UZ, rels)]
    covs = [M.entity_coverage(U, Z, rds) for (U, Z), rds in zip(UZ, rdss)]
    return ids, rdss, wms, covs


def unit_within(key):
    """All readings of one (approach, K, group) inside one approach: per fit (held-out, D1-M3, presence, coherence),
    per arm (stability gate) and per comparison (C6 fit pairs; journal-shaped and team-shaped tests)."""
    from . import measures as M
    from . import d1_extra as X
    from .swap_link_measure import people_entities, pair_mask
    approach, K, group = key
    byarm = _G["units"][key]
    fits = [(a, f) for a in sorted(byarm) for f in byarm[a]]
    ids, rdss, wms, covs = _load(fits)
    full = next((i for i, (a, _) in enumerate(fits) if a == "J2"), 0)          # the approach's full data (J2)
    rd_full = {rd.name: rd for rd in rdss[full]}
    n_art = rd_full["child_article"].shape[0]
    content = X._content(rd_full)
    masks = {e: pair_mask(E) for e, E in people_entities(approach, rd_full, n_art).items()}
    per_fit, ref_cache = {}, {}
    for i, (a, f) in enumerate(fits):
        rd_by = {rd.name: rd for rd in rdss[i]}
        dkey = json.dumps({k: v for k, v in (f["job"].get("arm") or {}).items() if k not in ("r", "j")}, sort_keys=True)
        if dkey not in ref_cache:
            ref_cache[dkey] = {r: A.degree_only_loss(rd) for r, rd in rd_by.items()}
        P = wms[i]["article"]["P"]
        per_fit[ids[i]] = {"arm": a, "seed": f["job"]["seed"], "epochs": f["result"]["epochs"],
                           "heldout": A.heldout_readings(f["measures"]),
                           "m3": A.loss_shares(f["result"]["final_relation_loss"], ref_cache[dkey],
                                               {r: rd.weight for r, rd in rd_by.items()}),
                           "presence": presence_readings(f["measures"]),
                           "coherence": coherence(P, masks), "idea": X.idea_from_P(P, content)}
    # C10 stability gate per arm (fit/aggregate.group_checks: coverage set of the arm's own seeds, seed 0)
    gate = {}
    for arm in byarm:
        idx = [i for i, (a, _) in enumerate(fits) if a == arm]
        if len(idx) < 2:
            continue
        placed = M.covered_entities([covs[i] for i in idx], COVERAGE_C)
        st = M.stability([wms[i] for i in idx], placed, seed=0)
        gate[arm] = {"gate_fails": [not s["passes"] for s in st["per_seed"]], "A_adjusted": st["A_adjusted"],
                     "B_adjusted": st["B_adjusted"]}
    fam_out = {}
    for RA, XA in WITHIN_FAMS:
        if RA not in byarm or XA not in byarm:
            continue
        idx = [i for i, (a, _) in enumerate(fits) if a in (RA, XA)]
        rng = np.random.default_rng([approach, K, group, 1073, A._seed(RA, XA)])
        common = sorted(set.intersection(*[set(wms[i]) for i in idx]) - {"journal"})
        covered = M.covered_entities([{f: covs[i][f] for f in common} for i in idx], COVERAGE_C)
        keep = covered["article"]
        live = _live(rdss[full], wms[full], common)
        e = {"covered_articles": int(keep.sum()), "common_facets": common, "pairs": {}}
        for i, j in itertools.combinations(idx, 2):
            e["pairs"][f"{ids[i]}|{ids[j]}"] = pair_readings(wms[i], wms[j], common, {f: covered[f] for f in common},
                                                             keep, live, rng)
        if (RA, XA) in JOURNAL_FAMS:
            jour = _G["journal_of_article"]; kj = keep & (jour >= 0)
            _, lab = np.unique(jour[kj], return_inverse=True); J = int(lab.max()) + 1 if kj.any() else 0
            e["m4"] = {ids[i]: (A.journal_shaped(wms[i]["article"]["P"][kj], lab, J, rng) if J else None) for i in idx}
            e["covered_with_journal"] = int(kj.sum())
        if (RA, XA) in TEAM_FAMS:
            team = _G["team_of_article"]
            e["team"] = {ids[i]: team_shaped(wms[i]["article"]["P"][keep], team[keep], rng) for i in idx}
        fam_out[A._fam(RA, XA)] = e
    return ("w", key), {"fits": per_fit, "fam": fam_out, "order": ids, "gate": gate}


def coverage_readings(covs, ents, rds1, rds2, facets):
    """3a M3 for one group. covs / ents: {1: [per-fit entity_coverage], 2: [...]} and {1: [load_entity], 2: [...]}."""
    from . import measures as M
    out = {"covered_share": {}, "placed_share": {}, "entity_coverage": {}}
    mean_cov = {}
    for a in (1, 2):
        cov = M.covered_entities([{f: c[f] for f in facets} for c in covs[a]], COVERAGE_C)
        out["covered_share"][str(a)] = {f: float(cov[f].mean()) for f in facets}
        out["placed_share"][str(a)] = {f: float(M.placed_entities([e[f]["reproduced_share"] for e in ents[a]],
                                                                   ents[a][0][f]["reproduced_share_degree_only"]).mean())
                                       for f in facets if f in ents[a][0]}
        mean_cov[a] = {f: np.vstack([c[f] for c in covs[a]]).mean(0) for f in facets}
    ties = {}
    for a, rds in ((1, rds1), (2, rds2)):
        by = {rd.name: rd for rd in rds}
        t = {f: np.zeros(len(mean_cov[1][f]), int) for f in facets}
        for f in facets:
            for r in SHARED_RELATIONS.get(f, ()):
                if r in by:
                    rd = by[r]
                    if rd.row_facet == f:
                        t[f] += np.bincount(rd.tie_row, minlength=len(t[f]))
                    if rd.col_facet == f:
                        t[f] += np.bincount(rd.tie_col, minlength=len(t[f]))
        ties[a] = t
    out["band_ties_differ"] = {f: int((ties[1][f] != ties[2][f]).sum()) for f in facets}   # must be 0 (shared cells)
    for f in facets:
        d = mean_cov[2][f] - mean_cov[1][f]; ok = np.isfinite(d)
        e = {"all": float(d[ok].mean()) if ok.any() else None, "entities": int(ok.sum())}
        if SHARED_RELATIONS.get(f):
            b = band_index(ties[1][f])
            e["bands"] = {band_name(k): {"mean": float(d[ok & (b == k)].mean()) if (ok & (b == k)).any() else None,
                                         "entities": int((ok & (b == k)).sum())} for k in range(len(BANDS))}
        out["entity_coverage"][f] = e
    return out


def author_readings(w1s, w2s, seeds1, seeds2, rd_aa, common, rng, sd=False):
    """3a M4 for one group: persons (author facet) with ≥ 2 articles. Only means and counts are returned; with sd=True
    (stage 4, owner 2026-12-15: "you can add the extra reporting") also the SD over pairs / seeds of each mean."""
    from . import measures as M
    n_auth, n_art = len(w1s[0]["author"]["P"]), len(w1s[0]["article"]["P"])
    persons = np.bincount(rd_aa.tie_row, minlength=n_auth) >= 2
    Xw = sp.csr_matrix((rd_aa.tie_val, (rd_aa.tie_row, rd_aa.tie_col)), shape=(n_auth, n_art))
    Xu = sp.csr_matrix((np.ones(len(rd_aa.tie_row)), (rd_aa.tie_row, rd_aa.tie_col)), shape=(n_auth, n_art))
    Xw, Xu = Xw[persons], Xu[persons]
    cross, cross_u, chance = [], [], []
    for i, wi in enumerate(w1s):
        Pa = wi["author"]["P"][persons]
        for j, wj in enumerate(w2s):
            if seeds1[i] == seeds2[j]:
                continue
            P2 = wj["article"]["P"][:, M.match(wi, wj, common)]
            Dw = derived_membership(Xw, P2)
            cross.append(agreement(Pa, Dw)); cross_u.append(agreement(Pa, derived_membership(Xu, P2)))
            chance.append(agreement(Pa, Dw[rng.permutation(len(Dw))]))
    own = [agreement(w["author"]["P"][persons], derived_membership(Xw, w["article"]["P"])) for w in w1s]
    own_u = [agreement(w["author"]["P"][persons], derived_membership(Xu, w["article"]["P"])) for w in w1s]
    seedp = [agreement(w1s[i]["author"]["P"][persons], w1s[j]["author"]["P"][:, M.match(w1s[i], w1s[j], common)][persons])
             for i, j in itertools.combinations(range(len(w1s)), 2) if seeds1[i] != seeds1[j]]
    m = lambda v: float(np.mean(v)) if v else None
    out = {"persons": int(persons.sum()), "cross_pairs": len(cross), "cross": m(cross), "cross_unweighted": m(cross_u),
           "chance": m(chance), "within_approach_1": m(own), "within_approach_1_unweighted": m(own_u),
           "approach_1_seed_pairs": m(seedp)}
    if sd:
        s_ = lambda v: float(np.std(v, ddof=1)) if len(v) > 1 else None
        out["sd"] = {"note": "SD over the pairs (cross, chance, approach_1_seed_pairs) or seeds (within_approach_1) the mean "
                             "is taken over; pairs share seeds, so this is the spread of one pair, not the SE of the mean",
                     "cross": s_(cross), "chance": s_(chance), "within_approach_1": s_(own),
                     "approach_1_seed_pairs": s_(seedp), "approach_1_seed_pairs_n": len(seedp)}
    return out


def unit_cross(key):
    """One (arm, K, group) across the approaches: C6 fit pairs (approach 1 vs approach 2), and at J2 3a's M3 and M4."""
    from . import measures as M
    from .aggregate import load_entity
    arm, K, group = key
    f1 = _G["units"][(1, K, group)][arm]; f2 = _G["units"][(2, K, group)][arm]
    fits = [("a1", f) for f in f1] + [("a2", f) for f in f2]
    ids, rdss, wms, covs = _load(fits)
    n1 = len(f1)
    shared = sorted(set(wms[0]) & set(wms[-1]))
    common = [f for f in shared if f != "journal"]
    covered = M.covered_entities([{f: c[f] for f in shared} for c in covs], COVERAGE_C)
    keep = covered["article"]
    live = _live(rdss[0], wms[0], common)
    rng = np.random.default_rng([K, group, 1074, A._seed(arm)])
    extra = (shared, {f: covered[f] for f in shared}) if "journal" in shared else None
    pairs = {f"{ids[i]}|{ids[j]}": pair_readings(wms[i], wms[j], common, {f: covered[f] for f in common}, keep, live, rng, extra)
             for i, j in itertools.combinations(range(len(fits)), 2)}
    out = {"fits": {ids[i]: {"arm": a, "seed": f["job"]["seed"]} for i, (a, f) in enumerate(fits)}, "order": ids,
           "fam": {A._fam("a1", "a2"): {"pairs": pairs, "covered_articles": int(keep.sum()), "common_facets": common,
                                       "shared_facets": shared}}}
    if arm == "J2":
        ents = {1: [load_entity(f["dir"]) for f in f1], 2: [load_entity(f["dir"]) for f in f2]}
        out["m3"] = coverage_readings({1: covs[:n1], 2: covs[n1:]}, ents, rdss[0], rdss[n1], shared)
        rd_aa = {rd.name: rd for rd in rdss[0]}["author_article"]
        out["m4"] = author_readings(wms[:n1], wms[n1:], [f["job"]["seed"] for f in f1], [f["job"]["seed"] for f in f2],
                                    rd_aa, common, rng)
    return ("x", (f"x_{arm}", K, group)), out


def _task(t):
    kind, key = t
    return unit_within(key) if kind == "w" else unit_cross(key)


# ================================================================================================ summaries
def gstats(units, approach, K, arm, fn):
    """{group: (mean over the arm's converged seeds, seed SD)}."""
    out = {}
    for (a, k, g), u in units.items():
        if a != approach or k != K:
            continue
        v = [fn(x) for x in u["fits"].values() if x["arm"] == arm]
        v = [x for x in v if x is not None]
        if v:
            out[g] = (float(np.mean(v)), float(np.std(v, ddof=1)) if len(v) > 1 else None)
    return out


def gm(d):
    return {g: v[0] for g, v in d.items()}


def seed_sd(d):
    v = [x[1] for x in d.values() if x[1] is not None]
    return float(np.mean(v)) if v else None


EX = lambda v: v["heldout"]["existence_sem"]
REF = lambda v: v["heldout"]["reference_sem"]
GAIN = lambda v: (v["heldout"]["existence_sem"] - v["heldout"]["reference_sem"]
                  if v["heldout"]["existence_sem"] is not None and v["heldout"]["reference_sem"] is not None else None)
VAL = lambda v: v["heldout"]["value_sem"]


def _gain_mean(units, a, K, arm):
    return mean_se(list(gm(gstats(units, a, K, arm, GAIN)).values()))["mean"]


def m2(units, approach, K, RA, XA, measures=("A_article", "B_article", "A_model", "B_model", "R2_article")):
    """C6 (paired seeds for every comparison, RL-440)."""
    r = A.m2_test(units, approach, K, RA, XA, measures=measures, paired_seeds=True)
    if r:
        for mn in (M2_MIN, M2_REPORTED):
            r[f"changed_at_{mn:g}"] = bool(r["p"] < ALPHA and r["drop"] >= mn)
        r["changed"] = r[f"changed_at_{M2_MIN:g}"]
    return r


def m4_journal(units, approach, K, RA, XA):
    r = A.m4_test(units, approach, K, RA, XA)
    if r:
        for mn in (COUNT_MIN, COUNT_REPORTED):
            r[f"more_at_{mn:g}"] = bool(r["p"] < ALPHA and r["delta_bar"] >= mn)
        r["more"] = r[f"more_at_{COUNT_MIN:g}"]
    return r


def _fam_values(units, approach, K, RA, XA, key, field):
    """{group: (reference fits' values, arm fits' values)} of a per-comparison test (key 'team' or 'm4')."""
    out = {}
    for (a, k, g), u in units.items():
        if a != approach or k != K or A._fam(RA, XA) not in u["fam"]:
            continue
        F = u["fam"][A._fam(RA, XA)].get(key) or {}
        ia = [i for i in u["order"] if u["fits"][i]["arm"] == RA]; ib = [i for i in u["order"] if u["fits"][i]["arm"] == XA]
        if any(F.get(i) is None for i in ia + ib):
            continue
        out[g] = ([F[i][field] for i in ia], [F[i][field] for i in ib])
    return out


def gate_summary(units, approach, K, arm):
    from .aggregate import count
    groups = [u["gate"][arm] for (a, k, _), u in sorted(units.items()) if a == approach and k == K and arm in u["gate"]]
    if not groups:
        return None
    c = count(groups, "gate_fails", 0.2)
    return {"K_fails": c["K_fails"] if c else None, "failures_per_group": c["failures_per_group"] if c else None,
            "A_adjusted": mean_se([g["A_adjusted"] for g in groups]), "B_adjusted": mean_se([g["B_adjusted"] for g in groups])}


def _coherence_names(units, a, K):
    for (ap, k, _), u in sorted(units.items()):
        if ap == a and k == K:
            return sorted({e for v in u["fits"].values() for e in (v.get("coherence") or {})})
    return []


def social_readings(units, a, K, RA, XA):
    """Affiliation held-out gain, people coherence and idea coherence: arm − reference, mean ± SE over groups."""
    rel = AFFIL[a]
    out = {}
    fns = {f"{rel} held-out gain": lambda v: v["heldout"]["social_gain"].get(rel)}
    for e in _coherence_names(units, a, K):
        fns[f"people coherence ({e})"] = lambda v, e=e: (v.get("coherence") or {}).get(e)
    for kx in ("idea_corr_w", "idea_excess"):
        fns[f"idea coherence ({kx})"] = lambda v, kx=kx: (v.get("idea") or {}).get(kx)
    for name, fn in fns.items():
        ga, gb = gstats(units, a, K, RA, fn), gstats(units, a, K, XA, fn)
        G = sorted(set(ga) & set(gb))
        if len(G) > 1:
            d = mean_se([gb[g][0] - ga[g][0] for g in G])
            out[name] = {"reference": float(np.mean([ga[g][0] for g in G])), "arm": float(np.mean([gb[g][0] for g in G])),
                         "arm_minus_reference": d["mean"], "se": d["se"], "reference_seed_sd": seed_sd(ga)}
    return out


def c_r_readings(units, a, K, RA, XA):
    """c_r of every relation: reference, arm, arm − reference ± SE (reported)."""
    rels = set()
    for (ap, k, _), u in units.items():
        if ap == a and k == K:
            for v in u["fits"].values():
                if v["arm"] in (RA, XA):
                    rels |= set(v["m3"]["c"])
    out = {}
    for r in sorted(rels):
        ga = gstats(units, a, K, RA, lambda v, r=r: v["m3"]["c"].get(r))
        gb = gstats(units, a, K, XA, lambda v, r=r: v["m3"]["c"].get(r))
        G = sorted(set(ga) & set(gb))
        out[r] = {"reference": mean_se([ga[g][0] for g in ga])["mean"], "arm": mean_se([gb[g][0] for g in gb])["mean"],
                  "difference": mean_se([gb[g][0] - ga[g][0] for g in G]) if len(G) > 1 else None,
                  "reference_seed_sd": seed_sd(ga)}
    return out


def summary_3a(uw, ux, K, arm="J2", full=True):
    s1, s2 = gstats(uw, 1, K, arm, EX), gstats(uw, 2, K, arm, EX)
    if not s1 or not s2:
        return None
    g1, g2 = _gain_mean(uw, 1, K, arm), _gain_mean(uw, 2, K, arm)
    base = (g1 + g2) / 2
    delta = DELTA_SHARE * base                                      # O1 (a): 10 % of the mean of both gains
    out = {"arm": arm, "gain": {"1": g1, "2": g2}, "delta": delta,
           "M1": compare(gm(s1), gm(s2), delta, "approach", ref_seed_sd={"1": seed_sd(s1), "2": seed_sd(s2)}, scale=base)}
    r1, r2 = gm(gstats(uw, 1, K, arm, REF)), gm(gstats(uw, 2, K, arm, REF))
    out["reference_max_abs_diff"] = max((abs(r1[g] - r2[g]) for g in set(r1) & set(r2)), default=None)  # shared cells
    v1, v2 = gstats(uw, 1, K, arm, VAL), gstats(uw, 2, K, arm, VAL)
    vbase = (mean_se(gm(v1).values())["mean"] + mean_se(gm(v2).values())["mean"]) / 2 if v1 and v2 else None
    out["value_reported"] = compare(gm(v1), gm(v2), DELTA_SHARE * vbase if vbase else None, "approach")
    ms = (("A_article", "B_article", "A_model", "B_model", "R2_article")
          + (("A_article_with_journal",) if arm.startswith("J2") else ()))
    out["M2"] = m2(ux, f"x_{arm}", K, "a1", "a2", measures=ms)
    out["reading"] = reading_3a(out["M1"]["class"], (out["M2"] or {}).get("changed"))
    if not full:
        return out
    out["half_split_margin"] = {"1": A.half_split_margin(list(gm(s1).values())), "2": A.half_split_margin(list(gm(s2).values()))}
    out["affiliation_gain"] = {str(a): {"relation": AFFIL[a], **mean_se(list(gm(gstats(
        uw, a, K, arm, lambda v, a=a: v["heldout"]["social_gain"].get(AFFIL[a]))).values()))} for a in (1, 2)}
    xs = [u for (ak, k, _), u in sorted(ux.items()) if ak == f"x_{arm}" and k == K]
    if xs and xs[0].get("m3"):
        m3s = [u["m3"] for u in xs]
        facets = sorted(m3s[0]["covered_share"]["1"])
        cov = {}
        for f in facets:
            e = {"covered_share": {a: mean_se([m["covered_share"][a][f] for m in m3s])["mean"] for a in ("1", "2")},
                 "covered_share_2_minus_1": mean_se([m["covered_share"]["2"][f] - m["covered_share"]["1"][f] for m in m3s]),
                 "placed_share": {a: mean_se([m["placed_share"][a].get(f) for m in m3s])["mean"] for a in ("1", "2")},
                 "entity_coverage_2_minus_1": mean_se([m["entity_coverage"][f]["all"] for m in m3s]),
                 "band_ties_differ_max": max(m["band_ties_differ"][f] for m in m3s)}
            if "bands" in m3s[0]["entity_coverage"][f]:
                e["bands"] = {b: {**mean_se([m["entity_coverage"][f]["bands"][b]["mean"] for m in m3s]),
                                  "entities_mean": float(np.mean([m["entity_coverage"][f]["bands"][b]["entities"] for m in m3s]))}
                              for b in m3s[0]["entity_coverage"][f]["bands"]}
            cov[f] = e
        out["M3"] = cov
        m4s = [u["m4"] for u in xs]
        out["M4"] = {k: mean_se([m[k] for m in m4s]) for k in ("cross", "cross_unweighted", "chance", "within_approach_1",
                                                                  "within_approach_1_unweighted", "approach_1_seed_pairs")}
        out["M4"]["persons"] = int(np.median([m["persons"] for m in m4s]))
        out["M4"]["cross_minus_seed_pairs"] = mean_se([m["cross"] - m["approach_1_seed_pairs"] for m in m4s])
    out["shares"] = {str(a): A.m3_summary(uw, a, K, arm) for a in (1, 2)}
    out["coherence"] = {}
    for a in (1, 2):
        out["coherence"][str(a)] = {
            **{f"people ({e})": mean_se(list(gm(gstats(uw, a, K, arm, lambda v, e=e: v["coherence"].get(e))).values()))
               for e in _coherence_names(uw, a, K)},
            **{k: mean_se(list(gm(gstats(uw, a, K, arm, lambda v, k=k: v["idea"].get(k))).values()))
               for k in ("idea_corr_w", "idea_excess")}}
    out["gate"] = {str(a): gate_summary(uw, a, K, arm) for a in (1, 2)}
    return out


def summary_3b(uw, a, K):
    R, X = "J2", "J2_A1"
    if not gstats(uw, a, K, X, EX):
        return None
    cr = lambda rel: (lambda v: v["m3"]["c"].get(rel))
    cp_r, cp_x = gstats(uw, a, K, R, cr("parent_child")), gstats(uw, a, K, X, cr("parent_child"))
    ca_r, ca_x = gstats(uw, a, K, R, cr("child_article")), gstats(uw, a, K, X, cr("child_article"))
    A0_cp, A0_ca = mean_se(gm(cp_r).values())["mean"], mean_se(gm(ca_r).values())["mean"]
    gain = _gain_mean(uw, a, K, R)
    B1 = compare(gm(cp_r), gm(cp_x), DELTA_SHARE * A0_cp, "arm", ref_seed_sd=seed_sd(cp_r))
    B2 = compare(gm(ca_r), gm(ca_x), DELTA_SHARE * A0_ca, "arm", ref_seed_sd=seed_sd(ca_r))
    sr, sx = gstats(uw, a, K, R, EX), gstats(uw, a, K, X, EX)
    B4 = compare(gm(sr), gm(sx), DELTA_SHARE * gain, "arm", ref_seed_sd=seed_sd(sr), scale=gain)
    per_group = {}
    for (ap, k, g), u in uw.items():
        if ap == a and k == K:
            cr_ = [v["presence"]["two_domain"] for v in u["fits"].values() if v["arm"] == R and v["presence"]]
            cx_ = [v["presence"]["two_domain"] for v in u["fits"].values() if v["arm"] == X and v["presence"]]
            if cr_ and cx_:
                per_group[g] = (cr_, cx_)
    B3 = count_compare(per_group, "less", seed=A._seed(a, K, "B3"))
    mr, mx = gstats(uw, a, K, R, lambda v: (v["presence"] or {}).get("min_mean")), gstats(uw, a, K, X, lambda v: (v["presence"] or {}).get("min_mean"))
    B3_cont = compare(gm(mr), gm(mx), DELTA_SHARE * mean_se(gm(mr).values())["mean"], "arm", ref_seed_sd=seed_sd(mr))
    crit = {"B1a": bool(B1.get("better_beyond_delta")) if "mean" in B1 else None,
            "B1b": bool(B1.get("interval_above_0")) if "mean" in B1 else None,
            "B2": bool(B2["non_inferior"]) if "mean" in B2 else None,
            "B3": (not B3["verdict"]) if B3 else None,
            "B4": bool(B4["non_inferior"]) if "mean" in B4 else None}
    return {"A0": {"c_cp": A0_cp, "c_ca": A0_ca, "gain": gain},
            "B1": B1, "B2": B2, "B3": B3, "B3_continuous_reported": B3_cont, "B4": B4, "B5": "deferred with the text check",
            "criteria": crit, "verdict": a1_verdict(crit),
            "M2": m2(uw, a, K, R, X), "c_r": c_r_readings(uw, a, K, R, X),
            "shares": {R: A.m3_summary(uw, a, K, R), X: A.m3_summary(uw, a, K, X)},
            "social": social_readings(uw, a, K, R, X), "gate": {R: gate_summary(uw, a, K, R), X: gate_summary(uw, a, K, X)}}


def summary_3c(uw, K):
    W, N = "J2", "J2_N"
    sn, sw = gstats(uw, 2, K, N, EX), gstats(uw, 2, K, W, EX)
    if not sn or not sw:
        return None
    gain = _gain_mean(uw, 2, K, N)
    M1 = compare(gm(sn), gm(sw), DELTA_SHARE * gain, "L2.4", ref_seed_sd=seed_sd(sn), scale=gain)
    aff = lambda v: v["heldout"]["social_gain"].get("article_affiliation")
    an, aw = gstats(uw, 2, K, N, aff), gstats(uw, 2, K, W, aff)
    aff_c = compare(gm(an), gm(aw), DELTA_SHARE * mean_se(gm(an).values())["mean"], "L2.4", ref_seed_sd=seed_sd(an))
    M2 = m2(uw, 2, K, N, W)
    team = count_compare(_fam_values(uw, 2, K, N, W, "team", "team_shaped"), "greater", seed=A._seed(2, K, "team"))
    mass = _fam_values(uw, 2, K, N, W, "team", "mass_in_shaped")
    if team:
        team["mass_reading_W_minus_N"] = mean_se([np.mean(w) - np.mean(n) for n, w in mass.values()])
        team["more"] = team["verdict"]
        det = []
        for (ap, k, _), u in uw.items():
            if ap == 2 and k == K and A._fam(W, N) in u["fam"]:
                for i, x in u["fam"][A._fam(W, N)]["team"].items():
                    if u["fits"][i]["arm"] == W:
                        det += x["shaped_detail"]
        team["W_shaped_communities"] = len(det)
        team["W_shaped_median"] = ({k: float(np.median([d[k] for d in det])) for k in ("s_k", "group_articles", "size")}
                                   if det else None)
    car = gstats(uw, 2, K, W, lambda v: v["m3"]["c"].get("article_article"))
    return {"M1": M1, "article_affiliation_gain": aff_c, "M2": M2, "M3_team": team,
            "c_article_article_W": {**mean_se(list(gm(car).values())), "seed_sd": seed_sd(car)},
            "action": action_3c(M1["class"], (team or {}).get("more"), (M2 or {}).get("changed")),
            "c_r": c_r_readings(uw, 2, K, N, W), "social": social_readings(uw, 2, K, N, W),
            "gate": {W: gate_summary(uw, 2, K, W), N: gate_summary(uw, 2, K, N)}}


def contrast(uw, a, K, R, X, journal):
    sr, sx = gstats(uw, a, K, R, EX), gstats(uw, a, K, X, EX)
    if not sr or not sx:
        return None
    gain = _gain_mean(uw, a, K, R)
    out = {"reference": R, "arm": X,
           "M1": compare(gm(sr), gm(sx), DELTA_SHARE * gain, "L2.4", ref_seed_sd=seed_sd(sr), scale=gain),
           "M2": m2(uw, a, K, R, X), "social": social_readings(uw, a, K, R, X),
           "gate": {R: gate_summary(uw, a, K, R), X: gate_summary(uw, a, K, X)}}
    if journal:
        out["M4_journal"] = m4_journal(uw, a, K, R, X)
    return out


def summary_3d(uw, ux, K, s3a):
    out = {}
    for a in (1, 2):
        e = {}
        da = contrast(uw, a, K, "J2", "J2_s065", True)
        if da:
            da["flags"] = [n for n, v in (("misleads", da["M1"]["class"] == "misleads"),
                                          ("memberships changed", (da["M2"] or {}).get("changed")),
                                          ("more journal-shaped", (da.get("M4_journal") or {}).get("more"))) if v]
            e["D-a"] = da
        db = contrast(uw, a, K, "J1", "J1_s065", False)
        if db:
            db["flags"] = [n for n, v in (("misleads", db["M1"]["class"] == "misleads"),
                                          ("memberships changed", (db["M2"] or {}).get("changed"))) if v]
            e["D-b"] = db
        dc = contrast(uw, a, K, "J1_s065", "J2_s065", True)
        w1 = contrast(uw, a, K, "J1", "J2", True)
        if dc:
            prob = lambda c: (bool((c.get("M4_journal") or {}).get("more") and (c.get("M2") or {}).get("changed"))
                              if c else None)
            dc["journal_problem"] = prob(dc)
            dc["at_W1"] = w1
            dc["journal_problem_at_W1"] = prob(w1)
            dc["flags"] = ["journal problem at 0.65 but not at W1"] if (dc["journal_problem"] and w1 is not None
                                                                         and not dc["journal_problem_at_W1"]) else []
            e["D-c"] = dc
        out[str(a)] = e
    dd = {}
    for arm in ("J2_s065", "J1_s065"):
        s = summary_3a(uw, ux, K, arm, full=False)
        if s and s3a:
            s["flags"] = [n for n, v in (("M1 class differs from 3a", s["M1"]["class"] != s3a["M1"]["class"]),
                                         ("M2 verdict differs from 3a", (s["M2"] or {}).get("changed") != (s3a["M2"] or {}).get("changed"))) if v]
        if s:
            dd[arm] = s
    out["D-d"] = dd
    return out


# ================================================================================================ driver
def label_for(K):
    def label(f):
        j = f["job"]; arm = A._arm_of(f)
        if arm not in ARMS.get(j["approach"], ()) or j["K"] != K:
            return None
        return arm if (j.get("arm") or {}).get("r") == R_STAR.get((j["approach"], K)) else None
    return label


def co_author_groups(build):
    """Connected components of the build's article×article ties; −1 for articles without a tie."""
    from scipy.sparse.csgraph import connected_components
    r, c, _ = build.ties("article_article"); n = build.sizes["article"]
    Gm = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(n, n)); Gm = Gm + Gm.T
    _, lab = connected_components(Gm, directed=False)
    tied = np.diff(Gm.indptr) > 0
    out = -np.ones(n, dtype=np.int64)
    _, out[tied] = np.unique(lab[tied], return_inverse=True)
    return out


def run(root, K, build=None, workers=1, groups=None, allow_incomplete=False):
    from . import data as D
    label = label_for(K)
    units, skipped = A.collect(root, STAGES[K], label, Ks=[K], groups=groups)
    found = defaultdict(int)
    for (a, k, g), u in units.items():
        for arm, fs in u.items():
            found[f"{a}|{arm}"] += len(fs)
    for key, n in skipped.items():
        a, _, arm = key.split("|"); found[f"{a}|{arm}"] += n
    n_groups = len(groups) if groups is not None else 10
    expected = {f"{a}|{arm}": 5 * n_groups for a in ARMS for arm in ARMS[a]}
    missing = {k: v - found.get(k, 0) for k, v in expected.items() if found.get(k, 0) < v}
    if missing and not allow_incomplete:
        raise SystemExit(f"fits missing (approach|arm: number): {missing} — wait for the jobs or pass --allow-incomplete")
    b = D.Build(build or D.BUILD)
    r, c, _ = b.ties("article_journal")
    jour = -np.ones(b.sizes["article"], dtype=np.int64); jour[r] = c
    team = co_author_groups(b)
    _G.update(units=units, journal_of_article=jour, team_of_article=team)
    tasks = [("w", k) for k in sorted(units)]
    for arm in CROSS_ARMS:
        for g in sorted({k[2] for k in units}):
            u1, u2 = units.get((1, K, g), {}), units.get((2, K, g), {})
            if len(u1.get(arm, [])) >= 2 and len(u2.get(arm, [])) >= 2:
                tasks.append(("x", (arm, K, g)))
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            res = dict(pool.imap_unordered(_task, tasks))
    else:
        res = dict(map(_task, tasks))
    uw = {k: v for (t, k), v in res.items() if t == "w"}
    ux = {k: v for (t, k), v in res.items() if t == "x"}
    rep = {"_status": {"K": K, "stage": STAGES[K], "build": b.path, "fits_found": dict(found), "missing": missing,
                       "non_converged_left_out": skipped, "co_author_groups": int(team.max()) + 1,
                       "tied_articles": int((team >= 0).sum()),
                       "fits_per_unit_arm": {f"{k[0]}|{k[1]}|{k[2]}": {a: len(v) for a, v in units[k].items()} for k in sorted(units)}}}
    rep["3a"] = summary_3a(uw, ux, K)
    rep["3b"] = {str(a): summary_3b(uw, a, K) for a in (1, 2)}
    rep["3c"] = summary_3c(uw, K)
    rep["3d"] = summary_3d(uw, ux, K, rep["3a"])
    rep["gate"] = {str(a): {arm: gate_summary(uw, a, K, arm) for arm in ARMS[a]} for a in (1, 2)}
    rep["_units_within"] = {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in uw.items()}
    rep["_units_cross"] = {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in ux.items()}
    return rep


# ================================================================================================ tables
def _f(x, fmt="+.4f"):
    return format(x, fmt) if isinstance(x, (int, float)) and not isinstance(x, bool) and x is not None and math.isfinite(x) else "—"


def _pm(e, fmt="+.4f"):
    return f"{_f(e.get('mean'), fmt)} ± {_f(e.get('se'), fmt.lstrip('+'))}" if e else "—"


def tables(rep):
    """Numbered Markdown tables (spec §7) with captions defining every column."""
    K = rep["_status"]["K"]; L = [f"# Stage 3 — analysis at K {K}\n"]
    t = 0

    def cap(text):
        """text = 'Title.* caption*' → '**Table n — Title.** caption' (caption defines every column)."""
        nonlocal t
        t += 1
        title, caption = text.split(".* ", 1)
        L.append(f"\n**Table {t} — {title}.** {caption.rstrip('*')}\n")
    s = rep.get("3a")
    rows = [("J2 (3a)", s)] + [(f"{a} (D-d)", x) for a, x in (rep["3d"].get("D-d") or {}).items()]
    cap("3a and D-d: approach 2 vs approach 1.* *Setting*: the arm both approaches are fitted at. *S₁, S₂*: semantic "
        "held-out existence score S (C2), mean over groups of the mean over seeds. *Δ ± SE*: S₂ − S₁, mean ± SE over the "
        "hold-out groups. *δ*: 10 % of the mean of both approaches' gains (O1). *% of gain*: Δ as a share of that mean gain. "
        "*Class*: at δ (C4), with the classes at 5 % / 20 % of the gain. *Drop, p*: membership drop (W̄ − C̄)/W̄ of Track A "
        "on articles and its permutation p (C6). *Changed*: p < 0.05 and drop ≥ 5 %. *Reading*: spec Table 2.*")
    L.append("| Setting | S₁ | S₂ | Δ ± SE | δ | % of gain | Class (5 % / 20 %) | Drop | p | Changed | Reading |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for name, x in rows:
        if not x or "mean" not in x["M1"]:
            L.append(f"| {name} | — | — | — | — | — | — | — | — | — | — |"); continue
        m, m2_ = x["M1"], x["M2"] or {}
        L.append(f"| {name} | {_f(m['ref_mean'], '.4f')} | {_f(m['arm_mean'], '.4f')} | {_f(m['mean'])} ± {_f(m['se'], '.4f')} | "
                 f"{_f(x['delta'], '.4f')} | {_f(m['pct_of_scale'], '+.1f')} % | {m['class']} ({m['class_at']['0.05']} / {m['class_at']['0.2']}) | "
                 f"{_f(m2_.get('drop'), '+.3f')} | {_f(m2_.get('p'), '.4f')} | {m2_.get('changed')} | {x['reading']} |")
    if s and s.get("M3"):
        cap("3a M3: coverage per facet, approach 2 − approach 1.* *Covered share*: share of the facet's entities with "
            "coverage ≥ 0.5 averaged over the group's seeds (RL-345), in each approach's own fits, mean over groups. "
            "*Δ covered ± SE*: approach 2 − approach 1, mean ± SE over groups. *Placed share*: the replaced placed rule, "
            "reported. *Δ coverage*: mean over entities of the difference in mean coverage, ± SE over groups. *Bands*: the "
            "same per tie-count band of the relations both approaches share (O9); organisations have no shared relation.*")
        L.append("| Facet | Covered 1 | Covered 2 | Δ covered ± SE | Placed 1 / 2 | Δ coverage ± SE | Δ coverage by band (1 / 2–3 / 4–7 / 8+) |")
        L.append("|---|---|---|---|---|---|---|")
        for f, e in s["M3"].items():
            bands = " / ".join(_f((e.get("bands") or {}).get(b, {}).get("mean"), "+.3f") for b in ("1", "2–3", "4–7", "8+")) if e.get("bands") else "—"
            L.append(f"| {f} | {_f(e['covered_share']['1'], '.3f')} | {_f(e['covered_share']['2'], '.3f')} | "
                     f"{_pm(e['covered_share_2_minus_1'], '+.3f')} | {_f(e['placed_share']['1'], '.3f')} / {_f(e['placed_share']['2'], '.3f')} | "
                     f"{_pm(e['entity_coverage_2_minus_1'], '+.3f')} | {bands} |")
    if s and s.get("M4"):
        m4 = s["M4"]
        cap("3a M4: authors' memberships.* *Persons*: authors with ≥ 2 articles (median over groups). Agreement = 1 − JS "
            "distance, mean over persons and fit pairs, then mean ± SE over groups. *Cross*: approach-1 fitted membership "
            "vs the tie-weighted mean of approach 2's article memberships (O8); *unweighted* beside. *Chance*: the same with "
            "the derived memberships shuffled over persons. *Within 1*: approach-1 fitted vs derived from approach 1's own "
            "articles (yardstick 1). *Seed pairs*: approach-1 fitted memberships across seed pairs (yardstick 2).*")
        L.append("| Persons | Cross | Cross unweighted | Chance | Within 1 | Seed pairs | Cross − seed pairs |")
        L.append("|---|---|---|---|---|---|---|")
        L.append(f"| {m4['persons']} | {_pm(m4['cross'], '.3f')} | {_pm(m4['cross_unweighted'], '.3f')} | {_pm(m4['chance'], '.3f')} | "
                 f"{_pm(m4['within_approach_1'], '.3f')} | {_pm(m4['approach_1_seed_pairs'], '.3f')} | {_pm(m4['cross_minus_seed_pairs'], '+.3f')} |")
    cap("3b: A1 criteria (spec Table 3), A1 − A0 per approach.* *Reading*: the quantity compared. *A0*: the reference's "
        "mean over groups. *Δ ± SE*: A1 − A0, mean ± SE over groups (B3: extra two-domain communities per fit). *Margin*: "
        "10 % of A0's value (B3: 0.2 communities per fit). *Bound*: B1 the 95 % lower bound; B2, B4 the one-sided 5 % "
        "lower bound Δ̄ − t SE; B3 the permutation p. *Holds*: the criterion's verdict (B1 (a) and (b) both shown, O3). "
        "*Beside*: equivalence / better beyond the margin (B2, B4).*")
    L.append("| Approach | Criterion | Reading | A0 | Δ ± SE | Margin | Bound / p | Holds | Beside |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for a in ("1", "2"):
        x = rep["3b"].get(a)
        if not x:
            L.append(f"| {a} | — | — | — | — | — | — | — | — |"); continue
        t95 = lambda c: c["ci95"][0] if "ci95" in c else None
        t90 = lambda c: c["ci90"][0] if "ci90" in c else None
        b1, b2, b3, b4 = x["B1"], x["B2"], x["B3"] or {}, x["B4"]
        L.append(f"| {a} | B1 (a) | c_cp | {_f(b1.get('ref_mean'), '.4f')} | {_f(b1.get('mean'))} ± {_f(b1.get('se'), '.4f')} | {_f(b1.get('delta'), '.4f')} | {_f(t95(b1))} | {x['criteria']['B1a']} | — |")
        L.append(f"| {a} | B1 (b) | c_cp | ″ | ″ | 0 | {_f(t95(b1))} | {x['criteria']['B1b']} | — |")
        L.append(f"| {a} | B2 | c_ca | {_f(b2.get('ref_mean'), '.4f')} | {_f(b2.get('mean'))} ± {_f(b2.get('se'), '.4f')} | {_f(b2.get('delta'), '.4f')} | {_f(t90(b2))} | {x['criteria']['B2']} | {b2.get('equivalent')} / {b2.get('better_beyond_delta')} |")
        L.append(f"| {a} | B3 | two-domain communities | {_f(b3.get('reference_mean'), '.2f')} | {_f(b3.get('delta_bar'), '+.2f')} ± {_f(b3.get('se'), '.2f')} | 0.2 | p {_f(b3.get('p'), '.4f')} | {x['criteria']['B3']} | continuous {_f(x['B3_continuous_reported'].get('mean'))} ± {_f(x['B3_continuous_reported'].get('se'), '.4f')} |")
        L.append(f"| {a} | B4 | S | {_f(b4.get('ref_mean'), '.4f')} | {_f(b4.get('mean'))} ± {_f(b4.get('se'), '.4f')} | {_f(b4.get('delta'), '.4f')} | {_f(t90(b4))} | {x['criteria']['B4']} | {b4.get('equivalent')} / {b4.get('better_beyond_delta')} |")
        v = x["verdict"]
        L.append(f"| {a} | **verdict** | | | | | | with B1 (a): {v['with_B1a']}; with B1 (b): {v['with_B1b']} | failing: {', '.join(v['failing']) or 'none'}; B1 readings disagree: {v['B1_readings_disagree']} |")
    c = rep.get("3c")
    if c:
        cap("3c: approach 2 with (W) and without (N) article×article.* *Reading*: the quantity. *N, W*: means over groups. "
            "*Δ ± SE*: W − N, mean ± SE over groups. *Margin*: 10 % of N's gain (M1) or of N's value; 0.2 per fit (team-shaped). "
            "*Verdict*: M1 class (L2.4); M2 'changed' (C6); team-shaped 'W has more' (C7, p beside).*")
        L.append("| Reading | N | W | Δ ± SE | Margin | Verdict |")
        L.append("|---|---|---|---|---|---|")
        m = c["M1"]; af = c["article_affiliation_gain"]; tm = c["M3_team"] or {}; m2_ = c["M2"] or {}
        L.append(f"| S (M1) | {_f(m.get('ref_mean'), '.4f')} | {_f(m.get('arm_mean'), '.4f')} | {_f(m.get('mean'))} ± {_f(m.get('se'), '.4f')} | {_f(m.get('delta'), '.4f')} | {m['class']} |")
        L.append(f"| article×affiliation gain | {_f(af.get('ref_mean'), '.4f')} | {_f(af.get('arm_mean'), '.4f')} | {_f(af.get('mean'))} ± {_f(af.get('se'), '.4f')} | {_f(af.get('delta'), '.4f')} | {af.get('class')} (reported) |")
        L.append(f"| memberships (M2) | — | — | drop {_f(m2_.get('drop'), '+.3f')} | 5 % | changed {m2_.get('changed')} (p {_f(m2_.get('p'), '.4f')}) |")
        L.append(f"| team-shaped per fit (M3) | {_f(tm.get('reference_mean'), '.2f')} | {_f(tm.get('arm_mean'), '.2f')} | {_f(tm.get('delta_bar'), '+.2f')} ± {_f(tm.get('se'), '.2f')} | 0.2 | more {tm.get('more')} (p {_f(tm.get('p'), '.4f')}) |")
        L.append(f"| c of article×article in W | — | {_pm(c['c_article_article_W'], '+.4f')} | — | — | reported |")
        L.append(f"\nAction (spec Table 4): {c['action']}\n")
    cap("3d: semantic share 0.65 (flags only).* *Contrast*: arm vs reference. *Δ ± SE*: S(arm) − S(reference), mean ± SE "
        "over groups. *δ*: 10 % of the reference's gain. *Class*: L2.4 names. *M2*: drop and 'changed' (C6). *Journal-shaped*: "
        "extra journal-shaped communities per fit and 'more' (C7). *Flags*: what goes to the owner (spec Table 5).*")
    L.append("| Approach | Contrast | Δ ± SE | δ | Class | M2 drop / changed | Journal-shaped Δ̄ / more | Flags |")
    L.append("|---|---|---|---|---|---|---|---|")
    for a in ("1", "2"):
        for nm, x in (rep["3d"].get(a) or {}).items():
            rowsx = [(nm, x)] + ([("D-c at W1", x["at_W1"])] if nm == "D-c" and x.get("at_W1") else [])
            for n2, y in rowsx:
                m = y["M1"]; m2_ = y["M2"] or {}; j = y.get("M4_journal") or {}
                L.append(f"| {a} | {n2}: {y['arm']} vs {y['reference']} | {_f(m.get('mean'))} ± {_f(m.get('se'), '.4f')} | {_f(m.get('delta'), '.4f')} | {m['class']} | "
                         f"{_f(m2_.get('drop'), '+.3f')} / {m2_.get('changed')} | {_f(j.get('delta_bar'), '+.2f')} / {j.get('more')} | {', '.join(y.get('flags', [])) or '—'} |")
    for arm, x in (rep["3d"].get("D-d") or {}).items():
        L.append(f"| 1 vs 2 | D-d at {arm} | {_f(x['M1'].get('mean'))} ± {_f(x['M1'].get('se'), '.4f')} | {_f(x['delta'], '.4f')} | {x['M1']['class']} | "
                 f"{_f((x['M2'] or {}).get('drop'), '+.3f')} / {(x['M2'] or {}).get('changed')} | — | {', '.join(x.get('flags', [])) or '—'} |")
    cap("Stability gate per arm (C10).* *Fails*: the arm fails the counting rule at 0.2. *Failures per group*: seeds failing "
        "the gate in each hold-out group. *Track A adjusted*: chance-adjusted Track A within the arm, mean ± SE over groups.*")
    L.append("| Approach | Arm | Fails | Failures per group | Track A adjusted |")
    L.append("|---|---|---|---|---|")
    for a, arms in rep["gate"].items():
        for arm, gt in arms.items():
            L.append(f"| {a} | {arm} | {gt['K_fails'] if gt else '—'} | {gt['failures_per_group'] if gt else '—'} | {_pm(gt['A_adjusted'], '.3f') if gt else '—'} |")
    return "\n".join(L) + "\n"


def _json_default(x):
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, np.integer):
        return int(x)
    if isinstance(x, np.floating):
        return float(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return str(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=ROOT); ap.add_argument("--K", type=int, required=True)
    ap.add_argument("--build", default=None); ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1); ap.add_argument("--groups", default="")
    ap.add_argument("--allow-incomplete", action="store_true")
    a = ap.parse_args()
    groups = [int(x) for x in a.groups.split(",") if x] or None
    rep = run(a.root, a.K, a.build, a.workers, groups, a.allow_incomplete)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(rep, open(a.out, "w"), indent=1, default=_json_default)
    md = tables(rep)
    open(os.path.splitext(a.out)[0] + ".md", "w").write(md)
    print(md)
    print(f"wrote {a.out} and {os.path.splitext(a.out)[0]}.md")


if __name__ == "__main__":
    main()
