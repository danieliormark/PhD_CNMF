# Planted-world test of links between communities (ticket 107; owner 2026-12-04: "please make a record to plan and run
# planted world test for the offdiagonal values while stage 3 will be fitting"; "please start building the planted
# off-diagonal test at K4"). Design: plans/ticket107-m1-chunk12v3-design.md, entry 2026-12-04 (proposal; details not
# decided) and RL-485.
#
# Question. Fitted core matrices are diagonal (off-diagonal share of rebuilt tie weight 0.000, RL-481); is that the data
# (no links between communities strong enough to detect) or the method on data this sparse (links that exist are turned
# into mixed memberships)?
#
# World (approach 2 unless the spec says "approach": 1 (approach-1 bridges arm, RL-518), K_true = 4, the trial's own facet
# sizes, missing rows and hold-out rules):
#   truth "fitted":    memberships and diagonal cores of a real stage-2 approach-2 K-4 fit at r* (one hold-out group per
#                      world seed, its lowest seed); realistic membership mixing and degrees; child hyperedges are the real
#                      ones, so the word-similarity regulariser (lambda_child) acts as in production.
#   truth "synthetic": as the code-check world (fit/worlds.planted_truth): 60 % pure members, 40 % mixed with main share
#                      0.55-0.85, primaries balanced over communities; entity scale = sqrt of the entity's real total tie
#                      count (so per-entity degrees follow the trial); identity cores. lambda_child = 0 (word similarity
#                      refers to the real children, not to the planted communities).
#   planted link: in one relation, for the community pairs (0, 1) and (2, 3), both directions, the core cell is set so that
#      the expected tie weight in block (k, l) is rho x sqrt(block (k, k) x block (l, l)), where block (k, l) = Z[k, l] x
#      (sum_i U_row[i, k]) x (sum_j U_col[j, l]) — a scale-free strength (rho = 0: no link, the false-detection control).
#   counts: Poisson, sampled exactly from the factor structure without forming the dense mean matrix (per block (k, l):
#      Poisson(s x block) events, each event's row drawn with probability U_row[:, k] / sum, column U_col[:, l] / sum;
#      cell counts are then Poisson with mean s x (U_row Z U_col^T)_ij). The scale s of each relation is set by bisection so
#      that the number of tied cells equals the trial relation's (x density for the denser arm). Article x journal: one
#      journal per observed article, drawn with probability proportional to the expected row (binary, as J2); article x
#      article: symmetric, no diagonal (events on unordered pairs).
#   masks: the trial's missing rows; one hold-out group drawn by the trial's rules (data._draw_tie_groups; empty cells as
#      data._draw_empty_groups, group 0 only); Frobenius normalisation of visible values; the production relation weights.
# Truth on the data's normalised scale: Z_true = Z_planted x s / fro (as fit/worlds.code_check_world), except (RL-523,
#   s_r audit, 2026-12-08) article x article: (Z + Z^T) x s / fro (unordered pairs: expected cell s (x_ij + x_ji)), and
#   article x journal: Z / (fro x mean row total) (expected cell P(j | i) / fro); see truth_on_data_scale. Worlds made
#   before RL-523 stored Z x s / fro and Z / fro there; their saved truth_Z.npz is converted by saved_truth_on_data_scale
#   (world.json without "truth_scale": "data").
# Planted mixed entities (proposal 3, RL-516; world spec key "bridges", absent = unchanged worlds): before the links are
#   planted and the ties drawn, a share of one facet's nearly single-dimension entities get loadings split between their
#   main dimension and its partner (PARTNER); see plant_bridges. Chosen entities are listed in world.json ("bridges").
import json, math, os
import numpy as np

from . import data as D

APPROACH = 2
PAIRS = ((0, 1), (2, 3))
TRUTH_STAGE_DIR = "/mnt/hum01-rds/Basov/p91688di/m1_fits"


# --------------------------------------------------------------------------------------------- truth
def truth_fit_dir(world_seed, K=4, approach=APPROACH):
    """The stage-2 fit at r* (J*) of the approach (default 2; approach 1 for the approach-1 bridges arm, RL-518) that is
    the planted truth of a world seed: hold-out group (world_seed - 1)
    mod 10, and among that group's fits the seed of rank (world_seed - 1) // 10 (rank 0 = lowest seed). World seeds 1-10
    are unchanged (lowest seed of group world_seed - 1); 11-50 (more worlds, RL-511) use the groups' other seeds."""
    os.environ.setdefault("M1_ALIGNED", "1")
    from .stage2_readings import stage2_cells
    g, rank = (world_seed - 1) % 10, (world_seed - 1) // 10
    t = [x for x in stage2_cells({approach: (K,)}) if x[3] == g]
    assert t, f"no stage-2 fits for group {g}"
    dirs = t[0][4]
    seeds = [json.load(open(d + "/spec.json"))["job"]["seed"] for d in dirs]
    assert rank < len(dirs), f"group {g} has {len(dirs)} fits, rank {rank} asked"
    return dirs[int(np.argsort(seeds, kind="stable")[rank])]


def fitted_truth(world_seed, K=4, approach=APPROACH):
    os.environ["M1_ALIGNED"] = "1"                       # aligned numbering: community k is the same across facets
    from .aggregate import load_UZ
    d = truth_fit_dir(world_seed, K, approach)
    U, Z = load_UZ(d)
    Z = {r: np.diag(np.diag(z)) for r, z in Z.items()}   # off-diagonal cells (at the positivity floor) set to 0
    return U, Z, d


def synthetic_truth(world_seed, rds, K=4):
    rng = np.random.default_rng(10_000 + world_seed)
    deg = {}
    for rd in rds:
        n_r = np.bincount(np.concatenate([rd.tie_row, rd.hid_tie_row]), minlength=rd.shape[0])
        n_c = np.bincount(np.concatenate([rd.tie_col, rd.hid_tie_col]), minlength=rd.shape[1])
        deg[rd.row_facet] = deg.get(rd.row_facet, 0) + n_r
        deg[rd.col_facet] = deg.get(rd.col_facet, 0) + n_c
    U = {}
    for f, d in deg.items():
        n = len(d)
        prim = np.arange(n) % K; rng.shuffle(prim)
        M = np.zeros((n, K)); M[np.arange(n), prim] = 1.0
        for i in np.nonzero(rng.random(n) < 0.4)[0]:
            other = rng.choice([k for k in range(K) if k != prim[i]])
            a = rng.uniform(0.55, 0.85); M[i, prim[i]] = a; M[i, other] = 1 - a
        theta = np.sqrt(np.maximum(d, 1) / np.maximum(d, 1).mean())
        U[f] = M * theta[:, None]
    Z = {rd.name: np.eye(K) for rd in rds}
    return U, Z


PARTNER = {0: 1, 1: 0, 2: 3, 3: 2}                      # planted dimension pairs (PAIRS): a bridge's second dimension


def plant_bridges(U, Z, relations, facet, share, fraction, min_main, min_degree, min_count, degree, rng):
    """Planted mixed entities ("bridges", proposal 3; RL-516). Among the facet's entities whose truth share on their
    largest dimension is >= min_main and whose trial tie count (all relations, visible + hidden) is >= min_degree, a
    random `fraction` (at least min_count, at most all) is chosen; each chosen entity's loadings are rewritten so that its
    membership share (weighted loadings, GLOSSARY "Column weights", computed on the truth) is 1 - share on its main
    dimension k and `share` on the partner dimension PARTNER[k], and 0 elsewhere, with its weighted row total unchanged.
    Returns (U with the facet replaced, info: entities, main, partner, shares on main / partner after the change)."""
    from . import measures as M
    Un, Zs = M.normalised(U, Z, relations)
    w = M.column_weights(Un, Zs, relations, facet)
    c = w / np.maximum(np.linalg.norm(U[facet], axis=0), 1e-300)   # weighted row y = U * c, share p = y / sum(y)
    y = U[facet] * c[None, :]
    P = y / np.maximum(y.sum(1, keepdims=True), 1e-300)
    elig = np.nonzero((P.max(1) >= min_main) & (degree >= min_degree))[0]
    n = min(len(elig), max(int(min_count), int(round(fraction * len(elig)))))
    pick = np.sort(rng.choice(elig, n, replace=False))
    main = P[pick].argmax(1); partner = np.array([PARTNER[int(k)] for k in main], dtype=np.int64)
    T = y[pick].sum(1)
    ynew = np.zeros((n, U[facet].shape[1]))
    ynew[np.arange(n), main] = (1 - share) * T; ynew[np.arange(n), partner] = share * T
    Uf = U[facet].copy(); Uf[pick] = ynew / c[None, :]
    U = dict(U); U[facet] = Uf
    Un2, Zs2 = M.normalised(U, Z, relations)                 # shares after the change (column norms / weights move a little)
    w2 = M.column_weights(Un2, Zs2, relations, facet)
    y2 = Un2[facet] * w2[None, :]; P2 = y2 / np.maximum(y2.sum(1, keepdims=True), 1e-300)
    info = {"facet": facet, "share": share, "fraction": fraction, "min_main": min_main, "min_degree": min_degree,
            "eligible": int(len(elig)), "entities": pick.tolist(), "main": main.tolist(), "partner": partner.tolist(),
            "share_main_after": P2[pick, main].tolist(), "share_partner_after": P2[pick, partner].tolist(),
            "degree": degree[pick].tolist()}
    return U, info


def plant_links(U, Z, rel, rho, row_f, col_f, pairs=PAIRS):
    """Core cells of relation rel for the planted pairs (both directions): expected block weight = rho x sqrt(within-k x
    within-l). Returns the new core and the planted share of the relation's expected tie weight."""
    z = Z.copy()
    a, b = U[row_f].sum(0), U[col_f].sum(0)
    for k, l in pairs:
        for p, q in ((k, l), (l, k)):
            z[p, q] = rho * math.sqrt(z[p, p] * a[p] * b[p] * z[q, q] * a[q] * b[q]) / (a[p] * b[q])
    B = z * np.outer(a, b)
    off = B.sum() - np.trace(B)
    return z, float(off / B.sum())


# --------------------------------------------------------------------------------------------- sampling
def _draw(p_cum, n, rng):
    return np.minimum(np.searchsorted(p_cum, rng.random(n) * p_cum[-1], side="right"), len(p_cum) - 1)


def sample_counts(Ua, z, Ub, s, rng, same_facet=False):
    """Poisson counts with mean s x (Ua z Ub^T), as (rows, cols, counts); same_facet: symmetric, no diagonal."""
    a, b = Ua.sum(0), Ub.sum(0)
    lam = s * z * np.outer(a, b)
    N = rng.poisson(lam)
    ca = [np.cumsum(Ua[:, k]) for k in range(Ua.shape[1])]
    cb = [np.cumsum(Ub[:, l]) for l in range(Ub.shape[1])]
    R, C = [], []
    for k, l in zip(*np.nonzero(N)):
        R.append(_draw(ca[k], N[k, l], rng)); C.append(_draw(cb[l], N[k, l], rng))
    r = np.concatenate(R) if R else np.zeros(0, np.int64); c = np.concatenate(C) if C else np.zeros(0, np.int64)
    m = Ub.shape[0]
    if same_facet:                                       # unordered pairs: mean of a pair = s(x_ij + x_ji); diagonal dropped
        keep = r != c; r, c = r[keep], c[keep]
        r, c = np.minimum(r, c), np.maximum(r, c)
    key, cnt = np.unique(r.astype(np.int64) * m + c, return_counts=True)
    r, c = key // m, key % m
    if same_facet:
        r, c, cnt = np.concatenate([r, c]), np.concatenate([c, r]), np.concatenate([cnt, cnt])
    return r, c, cnt.astype(float)


def calibrate_scale(Ua, z, Ub, target, seed, same_facet=False, iters=40):
    """Scale s with (number of tied cells) = target, by bisection on log s with common random numbers."""
    lo, hi = 1e-6, 1e6
    def nnz(s):
        return len(sample_counts(Ua, z, Ub, s, np.random.default_rng(seed), same_facet)[0])
    # bracket
    tot = float((z * np.outer(Ua.sum(0), Ub.sum(0))).sum())
    lo, hi = target / tot / 4, target / tot * 4
    while nnz(lo) > target: lo /= 4
    while nnz(hi) < target: hi *= 4
    for _ in range(iters):
        mid = math.sqrt(lo * hi)
        if nnz(mid) < target: lo = mid
        else: hi = mid
        if hi / lo < 1 + 1e-4:
            break
    return math.sqrt(lo * hi)


def sample_journal(Ua, z, Ub, obs_rows, rng):
    """One journal per observed article, P(j | i) proportional to (Ua z Ub^T)_ij; binary."""
    b = Ub.sum(0)
    W = (Ua[obs_rows] @ z) * b[None, :]                  # weight of column community l for article i
    W = W / W.sum(1, keepdims=True)
    cl = (W.cumsum(1) > rng.random(len(obs_rows))[:, None]).argmax(1)
    cb = [np.cumsum(Ub[:, l]) for l in range(Ub.shape[1])]
    cols = np.empty(len(obs_rows), np.int64)
    for l in np.unique(cl):
        m = cl == l; cols[m] = _draw(cb[l], int(m.sum()), rng)
    return obs_rows.astype(np.int64), cols, np.ones(len(obs_rows))


# --------------------------------------------------------------------------------------------- truth scale (RL-523)
TRUTH_FLOOR = 1e-7                                       # the positivity floor of the stored truth (as the fit's clamp)


def truth_on_data_scale(Zt, Ut, relations, fro_journal, obs_journal):
    """Planted core matrices on the scale of the expected data, the scale the fit sees (RL-523). Input: the truth before
    the floor, as make_world built it before RL-523 (z x s / fro; article x journal z / fro). Two relations change:
      article_article: ties are unordered pairs, so the expected cell is s (x_ij + x_ji) / fro -> Zt + Zt^T;
      article_journal: one journal per observed article, expected cell P(j | i) / fro = x_ij / (R_i fro), R_i = sum_j x_ij.
        This divides each row by its own total and is not of the form U Z U^T; the single factor used is the mean row
        total over observed articles: Zt / (fro x mean_i R_i(Zt)), which gives the truth the data's total (on average
        1 / fro per observed article, as the data).
    The other relations are unchanged (z x s / fro is their expected cell). Ut: the truth loadings (floored)."""
    Z = dict(Zt)
    if "article_article" in Z:
        Z["article_article"] = Zt["article_article"] + Zt["article_article"].T
    if "article_journal" in Z:
        a, b = relations["article_journal"]
        R = (Ut[a][obs_journal] @ Zt["article_journal"]) @ Ut[b].sum(0)
        Z["article_journal"] = Zt["article_journal"] / (fro_journal * R.mean())
    return Z


def saved_truth_on_data_scale(Zt_saved, Ut, relations, world_info, obs_journal):
    """truth_Z.npz of a fit made before RL-523 (world.json without "truth_scale") -> the truth make_world stores now.
    Cells at the floor are the planted core's zeros: set to 0, converted by truth_on_data_scale, floored again."""
    if world_info.get("truth_scale") == "data":
        return Zt_saved
    Z0 = {r: np.where(z <= TRUTH_FLOOR * (1 + 1e-9), 0.0, z) for r, z in Zt_saved.items()}
    fro_j = world_info["relations"]["article_journal"]["fro"] if "article_journal" in Z0 else None
    Z = truth_on_data_scale(Z0, Ut, relations, fro_j, obs_journal)
    return {r: np.maximum(z, TRUTH_FLOOR) for r, z in Z.items()}


_OBS_J = {}


def journal_obs_rows(approach=APPROACH):
    """Observed article rows of the trial's article x journal relation (hold-out group 0, as make_world)."""
    if approach not in _OBS_J:
        td = next((t for t in D.fit_data(D.Build(), approach, group=0) if t.name == "article_journal"), None)
        _OBS_J[approach] = None if td is None else np.nonzero(td.obs_row_mask)[0]
    return _OBS_J[approach]


# --------------------------------------------------------------------------------------------- relation data
def relation_data(name, shape, r, c, v, missing_rows, weight, rng, diag, group=None):
    """RelationData by the trial's rules: missing rows removed, one hold-out group (group 0) of ties and empty cells.
    group (RL-578, stage-2 recipe): None = unchanged (tie group 0 and one group of empty cells); 0..G-1 = the trial's full
    procedure — G tie groups and G disjoint groups of empty cells drawn with the same random numbers for every group
    value, so the G hold-outs of one world are disjoint, as the real data's ten groups — and group `group` hidden."""
    hidden = D.RELATIONS[name][4]
    keep = ~np.isin(r, missing_rows); r, c, v = r[keep], c[keep], v[keep]
    hid = np.zeros(len(r), bool); er = ec = np.zeros(0, np.int64)
    if hidden:
        nr = np.bincount(r, minlength=shape[0]); nc = np.bincount(c, minlength=shape[1])
        elig = (nr[r] >= 2) & (nc[c] >= 2)
        g = np.full(len(r), -1); g[elig] = D._draw_tie_groups(r[elig], c[elig], nr, nc, rng)
        hid = g == (0 if group is None else int(group))
        n, m = shape
        obs_rows = np.setdiff1d(np.arange(n), missing_rows)
        pos = np.full(n, -1, np.int64); pos[obs_rows] = np.arange(len(obs_rows))
        t = np.sort(pos[r] * m + c)
        n_empty = len(obs_rows) * m - len(t)
        per = int(min(D.EMPTY_CAP, math.floor(D.EMPTY_SHARE * n_empty)))
        if group is None:
            ranks = rng.choice(n_empty, per, replace=False)      # group 0 only (the trial draws G groups of this size)
        else:                                                    # G disjoint groups as the trial; keep group `group`
            ranks = rng.choice(n_empty, D.G * per, replace=False)[int(group) * per:(int(group) + 1) * per]
        q = ranks + np.searchsorted(t - np.arange(len(t)), ranks, side="right")
        er, ec = obs_rows[q // m], q % m
    obs = np.ones(shape[0], bool); obs[missing_rows] = False
    fro = float(np.sqrt(np.sum(v[~hid] ** 2)))
    v = v / fro
    return D.RelationData(name, D.RELATIONS[name][1], D.RELATIONS[name][2], shape, weight, D.RELATIONS[name][3],
                          r[~hid], c[~hid], v[~hid], obs, diag, r[hid], c[hid], v[hid], er, ec, fro)


def make_world(spec, build=None):
    """spec: {"truth": "fitted"|"synthetic", "world_seed": int, "link_relation": str, "rho": float, "density": float, "K": 4}
    (+ optional "approach": 1 | 2, default 2 — approach-1 bridges arm, RL-518; absent = worlds unchanged; + optional
    "bridges", RL-516; + optional "degrees": "real" with "values": "real" | "count" and "sweeps" — degree-preserving
    worlds W2 / W1, RL-569, fit/degree_worlds.py; absent = W0; + optional "aa_values": "carry" | "rank" — W2 article×article
    values, RL-570 options (a) / (b); + optional "holdout_group": 0..9 — stage-2 recipe, RL-578). Returns (rds, U_true, Z_true on the data's scale, info)."""
    build = build or D.Build()
    K = spec.get("K", 4); ws = int(spec["world_seed"])
    ap = int(spec.get("approach", APPROACH))
    trial = D.fit_data(build, ap, group=0)
    if spec["truth"] == "fitted":
        U, Z, src = fitted_truth(ws, K, ap)
    else:
        U, Z = synthetic_truth(ws, trial, K); src = None
    rng = np.random.default_rng(20_000 + ws)
    rds, Zt, info = [], {}, {"truth_source": src, "relations": {}}
    if "approach" in spec:
        info["approach"] = ap
    if spec.get("bridges"):                              # planted mixed entities (proposal 3, RL-516); absent: unchanged
        bs = spec["bridges"]
        rel = {td.name: (td.row_facet, td.col_facet) for td in trial}
        f = bs["facet"]; deg = 0
        for td in trial:
            for fac, idx, n in ((td.row_facet, np.concatenate([td.tie_row, td.hid_tie_row]), td.shape[0]),
                                (td.col_facet, np.concatenate([td.tie_col, td.hid_tie_col]), td.shape[1])):
                if fac == f:
                    deg = deg + np.bincount(idx, minlength=n)
        U, info["bridges"] = plant_bridges(U, Z, rel, f, float(bs["share"]), float(bs.get("fraction", 0.1)),
                                           float(bs.get("min_main", 0.9)), int(bs.get("min_degree", 2)),
                                           int(bs.get("min_count", 20)), deg, np.random.default_rng(30_000 + ws))
    for td in trial:
        name, a, b = td.name, td.row_facet, td.col_facet
        z = Z[name].copy(); planted = 0.0
        if name == spec["link_relation"] and spec["rho"] > 0:
            z, planted = plant_links(U, Z[name], name, float(spec["rho"]), a, b)
        missing = np.nonzero(~td.obs_row_mask)[0]
        ua = U[a].copy(); ua[missing] = 0.0                  # missing rows carry no ties (their mass is not sampled)
        target = len(td.tie_row) + len(td.hid_tie_row)
        rs = int(1_000 * ws + sum(map(ord, name)))
        deg = spec.get("degrees")                           # degree-preserving worlds (RL-569); absent: W0, unchanged
        if name == "article_journal":                       # one journal per observed article (J2, binary); density n/a
            obs_rows = np.nonzero(td.obs_row_mask)[0]
            s = None
            if deg is None:
                r, c, v = sample_journal(U[a], z, U[b], obs_rows, np.random.default_rng(rs))
        else:
            dens = float(spec.get("density", 1.0))
            s = calibrate_scale(ua, z, U[b], int(round(target * dens)), rs, same_facet=td.diag_masked)
            if deg is None:
                r, c, v = sample_counts(ua, z, U[b], s, np.random.default_rng(rs), same_facet=td.diag_masked)   # = calibration draw
        if deg is not None:                                 # real tie counts on both sides; partners from the truth
            assert deg == "real" and float(spec.get("density", 1.0)) == 1.0, (deg, spec.get("density"))
            from .degree_worlds import draw_relation
            r, c, v, dinfo = draw_relation(td, ua, z, U[b], s, int(spec.get("sweeps", 50)), spec.get("values", "real"),
                                           40_000 + rs, aa_values=spec.get("aa_values", "carry"))
            dinfo.pop("trace", None)
            info.setdefault("degree_chain", {})[name] = dinfo
        rd = relation_data(name, td.shape, r, c, v, missing, td.weight, rng, td.diag_masked, spec.get("holdout_group"))
        rds.append(rd)
        if s is not None:
            Zt[name] = z * s / rd.fro
        else:                                               # journal: expected value of a cell = P(j | i) (row-normalised)
            Zt[name] = z / rd.fro                           # (scale only; the journal truth is a conditional distribution)
        if s is not None:                                   # expected tie weight per community block, as shares
            Bt = z * np.outer(ua.sum(0), U[b].sum(0))
        else:
            obs_rows = np.nonzero(td.obs_row_mask)[0]
            Wr = (U[a][obs_rows] @ z) * U[b].sum(0)[None, :]
            Bt = (U[a][obs_rows] / Wr.sum(1, keepdims=True)).sum(0)[:, None] * z * U[b].sum(0)[None, :]   # sum_i P(k-l block | i)
        info["relations"][name] = {"truth_blocks": (Bt / Bt.sum()).tolist(),
                                   "trial_ties": int(target), "world_ties": int(len(r)), "scale": s,
                                   "planted_offdiag_share_expected": planted, "fro": rd.fro,
                                   "visible": int(len(rd.tie_row)), "hidden": int(len(rd.hid_tie_row)),
                                   "hidden_empty": int(len(rd.hid_empty_row))}
    Ut = {f: np.maximum(u, TRUTH_FLOOR) for f, u in U.items()}
    tdj = next((td for td in trial if td.name == "article_journal"), None)      # truth on the data's scale (RL-523)
    Zt = truth_on_data_scale(Zt, Ut, {td.name: (td.row_facet, td.col_facet) for td in trial},
                             info["relations"]["article_journal"]["fro"] if tdj is not None else None,
                             np.nonzero(tdj.obs_row_mask)[0] if tdj is not None else None)
    info["truth_scale"] = "data"
    if spec.get("degrees") is not None:                 # truth cores are W0's expectations: approximate here (design §5)
        info["degrees"] = spec["degrees"]; info["values"] = spec.get("values", "real")
        if "aa_values" in spec:
            info["aa_values"] = spec["aa_values"]
    if "holdout_group" in spec:
        info["holdout_group"] = int(spec["holdout_group"])
    Zt = {r: np.maximum(z, TRUTH_FLOOR) for r, z in Zt.items()}
    return rds, Ut, Zt, info


# --------------------------------------------------------------------------------------------- jobs
# Production settings of the approach-2 K-4 stage-2 fits at r* = 0.3 (J2), copied from their spec.json.
BASE_JOB = {"K": 4, "approach": 2, "arm": {"basis": 2153.7529, "basis_source": "interpolated", "j": "J2", "r": 0.3},
            "beta": 1, "dtype": "float32", "frac": 0.03, "group": 0, "lambda_from_r": True, "lr_mode": "recompute",
            "max_epochs": 8000, "offdiag_level": 0.1, "offdiag_semantic": True, "social_link_start": "diagonal",
            "start": "nndsvd_sub0.8", "warmup": 300}
LAMBDA_CHILD = {"lambda_child": 646.1258693767483, "w_form": "contrast"}


def jobs(stage="planted_offdiag", truths=("fitted", "synthetic"), rhos=(0.0, 0.1, 0.3, 0.6),
         link_relations=("parent_child", "child_article", "article_affiliation", "article_article", "article_journal"),
         densities=(1.0, 4.0), starts=("production", "truth"),
         world_seeds=(1, 2, 3, 4, 5), bridge=True):
    """Arms approved by the owner 2026-12-04 (RL-486), every approach-2 relation as link carrier (owner: "experiment with
    different options in terms of which relations can carry the link"); rho = 0 is one world per seed (no link relation)."""
    out = []
    for tr in truths:
        for ws in world_seeds:
            for dens in densities:
                for st in starts:
                    for rho in rhos:
                        for lr in (link_relations if rho > 0 else ("none",)):
                            j = dict(BASE_JOB, seed=ws, stage=stage,
                                     terms=dict(LAMBDA_CHILD) if tr == "fitted" else {},
                                     world={"truth": tr, "world_seed": ws, "link_relation": lr, "rho": rho,
                                            "density": dens, "K": 4, "start": st})
                            if tr == "synthetic":
                                j["arm"] = dict(j["arm"], r=0.0)
                            out.append(j)
    if bridge:                                     # bridging arm (owner 2026-12-04, RL-488): fitted truth fitted with
        for ws in world_seeds:                     # lambda_child = 0 (as synthetic), production start, density x 1, so
            for rho in rhos:                       # fitted vs synthetic can be split into truth and regulariser effects
                for lr in (link_relations if rho > 0 else ("none",)):
                    j = dict(BASE_JOB, seed=ws, stage=stage, terms={},
                             world={"truth": "fitted", "world_seed": ws, "link_relation": lr, "rho": rho,
                                    "density": 1.0, "K": 4, "start": "production", "lambda_child": 0.0})
                    j["arm"] = dict(j["arm"], r=0.0)
                    out.append(j)
    return out


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--truths", default="fitted,synthetic")
    a = ap.parse_args()
    js = jobs(truths=tuple(a.truths.split(",")), bridge="fitted" in a.truths)
    with open(a.out, "w") as fh:
        for j in js:
            fh.write(json.dumps(j, sort_keys=True) + "\n")
    print(len(js), "jobs ->", a.out)
