# Degree-preserving no-link worlds (RL-569 design, plans/ticket107_layer2/degree_preserving_worlds.md; owner 2026-12-11:
# "yes, implement and run checks C1–C4"). A world keeps every entity's real tie count in every relation (row and column
# side); which partners it ties to is drawn from the truth model:
#     P(B | all tie counts) ∝ Π_{ties (i, j)} w_ij,   w_ij = e^{λ_ij} − 1,   λ_ij = s_r x̂_ij,   x̂ = U_a Z U_b^T,
# i.e. the current world's Poisson model (W0) conditioned on the real tie counts. Sampled by a Metropolis swap chain
# started from the real ties:
#   bipartite:   ties (a, b), (c, d) -> (a, d), (c, b); rejected if a = c, b = d or a new tie already exists;
#                accepted with probability min(1, w_ad w_cb / (w_ab w_cd)). Proposal symmetric -> the target is stationary;
#                interchanges connect all 0/1 matrices with the same margins (Ryser 1957).
#   undirected (article×article, no self-ties): edges {a, b}, {c, d} -> {a, d}, {c, b} or {a, c}, {b, d} (½ each);
#                λ_ij = s (x̂_ij + x̂_ji) as W0's unordered pairs.
#   article×journal: one journal per observed article (as W0); journals exchanged between two articles; w_ij = x̂_ij
#                (each article's normaliser cancels in the ratio).
# Tie values (arms): "count" (W1) = zero-truncated Poisson(λ_ij), W0's value distribution given a tie (journal: 1);
# "real" (W2) = the real tie's value, carried with the damped-side entity (CARRY): rows in child×article, parent×child,
# author×affiliation, article×affiliation; the article (column) in author×article; in article×article each value stays
# with one of its tie's original endpoints; journal 1.
import math
import numpy as np

CARRY = {"child_article": "row", "parent_child": "row", "author_affiliation": "row", "article_affiliation": "row",
         "author_article": "col", "article_article": "endpoint", "article_journal": None}
CHUNK = 1 << 16


def swap_chain(rows, cols, vals, logw, n_prop, rng, undirected=False, carry="row", track=None, every=None):
    """Metropolis swap chain on a tie set with fixed tie counts. rows, cols: one entry per tie (undirected: one entry per
    edge, any orientation); vals: values carried as `carry` says (None: no values); logw(i, j): log weight of a tie.
    track(R, C): called every `every` proposals (and at the start) with the current ties; its results are returned.
    Returns (rows, cols, vals, stats)."""
    R, C = [int(x) for x in rows], [int(x) for x in cols]
    V = None if vals is None else [float(x) for x in vals]
    n = len(R)
    M = int(max(max(R), max(C))) + 1
    key = (lambda i, j: (i * M + j) if i < j else (j * M + i)) if undirected else (lambda i, j: i * M + j)
    S = set(key(i, j) for i, j in zip(R, C))
    assert len(S) == n, "duplicate ties in the start"
    acc = rej_struct = rej_mh = 0
    trace = [track(R, C)] if track else []
    done = 0
    while done < n_prop:
        m = min(CHUNK, n_prop - done)
        T1 = rng.integers(0, n, m).tolist(); T2 = rng.integers(0, n, m).tolist()
        LU = np.log(rng.random(m)).tolist(); O = (rng.random(m) < 0.5).tolist()
        for x in range(m):
            g = done + x                                  # state after g proposals (rejections count as steps)
            if track and every and g and g % every == 0:
                trace.append(track(R, C))
            t1, t2 = T1[x], T2[x]
            if t1 == t2:
                rej_struct += 1; continue
            a, b, c, d = R[t1], C[t1], R[t2], C[t2]
            if undirected:
                if O[x]:
                    n1, n2 = (a, d), (c, b)
                else:
                    n1, n2 = (a, c), (b, d)
                if n1[0] == n1[1] or n2[0] == n2[1]:
                    rej_struct += 1; continue
            else:
                if a == c or b == d:
                    rej_struct += 1; continue
                n1, n2 = (a, d), (c, b)
            k1, k2 = key(*n1), key(*n2)
            if k1 == k2 or k1 in S or k2 in S:
                rej_struct += 1; continue
            if LU[x] >= logw(*n1) + logw(*n2) - logw(a, b) - logw(c, d):
                rej_mh += 1; continue
            S.discard(key(a, b)); S.discard(key(c, d)); S.add(k1); S.add(k2)
            R[t1], C[t1] = n1; R[t2], C[t2] = n2
            if V is not None and carry == "col":          # (a, d) takes d's value (from t2), (c, b) takes b's (from t1)
                V[t1], V[t2] = V[t2], V[t1]
            acc += 1                                      # "row" and "endpoint": values stay in their slots (row a / c)
        done += m
    if track and every and n_prop % every == 0:
        trace.append(track(R, C))
    stats = {"proposals": int(n_prop), "accepted": acc, "rejected_structural": rej_struct, "rejected_weight": rej_mh,
             "trace": trace}
    return np.array(R, np.int64), np.array(C, np.int64), (None if V is None else np.array(V)), stats


def weight_fn(ua, z, ub, s, kind):
    """log w(i, j) of the truth: kind "pair" (bipartite), "undirected", "journal"."""
    A = (ua @ z).tolist(); B = ub.tolist()
    if kind == "journal":
        return lambda i, j: math.log(sum(p * q for p, q in zip(A[i], B[j])))
    if kind == "undirected":
        Bt = (ub @ z.T).tolist(); Aa = ua.tolist()      # x̂_ji = ua[j] z ub[i]^T = (ub z^T)[i] · ua[j]
        return lambda i, j: math.log(math.expm1(s * (sum(p * q for p, q in zip(A[i], B[j]))
                                                     + sum(p * q for p, q in zip(Bt[i], Aa[j])))))
    return lambda i, j: math.log(math.expm1(s * sum(p * q for p, q in zip(A[i], B[j]))))


def lam(ua, z, ub, s, r, c, undirected=False):
    x = np.einsum("ik,ik->i", ua[r] @ z, ub[c])
    if undirected:
        x = x + np.einsum("ik,ik->i", ua[c] @ z, ub[r])
    return s * x


def zero_truncated_poisson(lmb, rng):
    from scipy.stats import poisson
    p0 = np.exp(-lmb)
    u = p0 + (-np.expm1(-lmb)) * rng.random(len(lmb))
    x = poisson.ppf(u, lmb)
    x[~np.isfinite(x)] = 1.0
    return np.maximum(x, 1.0)


def real_ties(td):
    r = np.concatenate([td.tie_row, td.hid_tie_row]).astype(np.int64)
    c = np.concatenate([td.tie_col, td.hid_tie_col]).astype(np.int64)
    v = np.concatenate([td.tie_val, td.hid_tie_val]).astype(float)
    if td.diag_masked:                                    # stored both directions: keep one per edge
        k = r < c; r, c, v = r[k], c[k], v[k]
    return r, c, v


def draw_relation(td, ua, z, ub, s, sweeps, values, seed, track=None, every=None, start=None, uniform_sweeps=0,
                  aa_values="carry"):
    """World ties of one relation with the real tie counts. Returns (rows, cols, values) in W0's layout (article×article
    both directions), and info. start: optional (rows, cols, vals) to start from instead of the real ties;
    uniform_sweeps: sweeps with all weights 1 first (a randomised start, check C3).
    aa_values (W2, undirected relation only; RL-570 options): "carry" = (a) each value stays with one of its tie's
    original ends (unchanged default); "rank" = (b) the real values are reassigned to the world ties by rank of the two
    ends' tie-count product (largest real value to the world tie with the smallest product, as in the real data, where
    values fall with both ends' tie counts; ties in the product broken at random)."""
    name = td.name
    r0, c0, v0 = real_ties(td)
    und = bool(td.diag_masked)
    kind = "journal" if name == "article_journal" else ("undirected" if und else "pair")
    rng = np.random.default_rng(seed)
    r, c, v = (r0, c0, v0) if start is None else start
    carry = CARRY.get(name, "row")
    info = {}
    if uniform_sweeps:
        r, c, v, st = swap_chain(r, c, v, lambda i, j: 0.0, uniform_sweeps * len(r), rng, und, carry)
        info["uniform"] = {k: st[k] for k in st if k != "trace"}
    lw = weight_fn(ua, z, ub, s, kind)
    r, c, v, st = swap_chain(r, c, v, lw, sweeps * len(r), rng, und, carry, track, every)
    info.update({k: st[k] for k in st if k != "trace"}); info["trace"] = st["trace"]
    info["sweeps"] = sweeps
    M = int(max(r0.max(), c0.max(), r.max(), c.max())) + 1
    kk = lambda a, b: (np.minimum(a, b) * M + np.maximum(a, b)) if und else a * M + b
    info["retained_real_tie_share"] = float(np.isin(kk(r, c), kk(r0, c0)).mean())
    if kind == "journal":
        val = np.ones(len(r))
    elif values == "count":
        val = zero_truncated_poisson(lam(ua, z, ub, s, r, c, und), np.random.default_rng(seed + 7))
    else:
        assert values == "real", values
        val = v
        if und and aa_values == "rank":                   # option (b): values by rank of the ends' tie-count product
            n = np.bincount(np.concatenate([r0, c0]), minlength=M)
            rr = np.random.default_rng(seed + 11)
            o0 = np.lexsort((rr.random(len(r0)), n[r0] * n[c0]))          # real ties, product ascending
            o1 = np.lexsort((rr.random(len(r)), n[r] * n[c]))              # world ties, product ascending
            val = np.empty(len(r)); val[o1] = v0[o0]
            info["aa_values"] = "rank"
        else:                                             # "rank" applies to the undirected relation only
            assert aa_values in ("carry", "rank"), aa_values
    if und:
        r, c, val = np.concatenate([r, c]), np.concatenate([c, r]), np.concatenate([val, val])
    return r, c, val, info
