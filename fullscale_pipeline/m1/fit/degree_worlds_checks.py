# Checks C1–C4 of the degree-preserving worlds (RL-569 design §6; owner 2026-12-11: "yes, implement and run checks
# C1–C4"). No fits. Output: fit/results/degree_worlds/checks_c1.json, checks_c2_c4.json, checks_c3.json (+ .log).
#   C1  exactness on small cases: chain frequencies vs exact enumeration (total variation distance, TV), yardstick = TV of
#       exact samples of the same size; value carrying keeps the damped side's values.
#   C2  every entity's tie count in every relation equals the real one (W2 and W1, worlds 1–3, both approaches); W1 and
#       W2 share tie locations.
#   C3  mixing (world 1 per approach, every relation): chain A from the real ties, chain B from a start randomised with
#       all weights 1 (20 sweeps); 100 weighted sweeps each; per sweep the retained real-tie share and the within-community
#       tie share (owner-approved concepts, 2026-12-11).
#   C4  W0 vs W2 on worlds 1–3: within-community tie share (real data, W0, W2 = W1), retained real-tie share, world / real
#       tie-count ratio, damped-side value totals world / real.
import itertools, json, math, os, sys, time
import numpy as np

os.environ.setdefault("M1_ALIGNED", "1")
OUT = "fit/results/degree_worlds"


# --------------------------------------------------------------------------------------------- C1
def enumerate_bipartite(rs, cs):
    n, m = len(rs), len(cs)
    rows = [list(itertools.combinations(range(m), k)) for k in rs]
    out = []
    for choice in itertools.product(*rows):
        col = np.zeros(m, int)
        for ch in choice:
            col[list(ch)] += 1
        if list(col) == list(cs):
            out.append(frozenset((i, j) for i, ch in enumerate(choice) for j in ch))
    return out


def enumerate_undirected(deg):
    n = len(deg); E = list(itertools.combinations(range(n), 2)); k = sum(deg) // 2
    out = []
    for es in itertools.combinations(E, k):
        d = np.zeros(n, int)
        for a, b in es:
            d[a] += 1; d[b] += 1
        if list(d) == list(deg):
            out.append(frozenset(es))
    return out


def c1_case(name, states, W, undirected, n_samples=20000, every=25, seed=1, reps=200):
    from fit.degree_worlds import swap_chain
    lw = np.log(W)
    def logp(s):
        return sum(lw[i, j] for i, j in s)
    p = np.array([math.exp(logp(s)) for s in states]); p /= p.sum()
    idx = {s: k for k, s in enumerate(states)}
    s0 = sorted(states[0])
    r0 = np.array([e[0] for e in s0]); c0 = np.array([e[1] for e in s0])
    norm = (lambda i, j: (min(i, j), max(i, j))) if undirected else (lambda i, j: (i, j))
    track = lambda R, C: idx[frozenset(norm(i, j) for i, j in zip(R, C))]
    rng = np.random.default_rng(seed)
    burn = 5000
    _, _, _, st = swap_chain(r0, c0, None, lambda i, j: lw[i, j], burn + n_samples * every, rng, undirected, "row",
                             track=track, every=every)
    tr = np.array(st["trace"][1 + burn // every:])
    f = np.bincount(tr, minlength=len(states)) / len(tr)
    tv = 0.5 * np.abs(f - p).sum()
    rr = np.random.default_rng(seed + 1)
    yard = [0.5 * np.abs(np.bincount(rr.choice(len(states), len(tr), p=p), minlength=len(states)) / len(tr) - p).sum()
            for _ in range(reps)]
    return {"case": name, "states": len(states), "visited": int((f > 0).sum()), "samples": int(len(tr)),
            "tv_chain": float(tv), "tv_exact_median": float(np.median(yard)), "tv_exact_q95": float(np.quantile(yard, 0.95)),
            "accepted_share": st["accepted"] / st["proposals"]}


def c1_carry(seed=3):
    """Value carrying: 'row' keeps each row's value multiset, 'col' each column's (random 30×40 tie set, 400 ties)."""
    from fit.degree_worlds import swap_chain
    rng = np.random.default_rng(seed)
    keys = rng.choice(30 * 40, 400, replace=False); r, c = keys // 40, keys % 40
    v = rng.random(400); W = rng.lognormal(0, 1, (30, 40)); lw = np.log(W)
    out = {}
    for carry, side in (("row", 0), ("col", 1)):
        R, C, V, st = swap_chain(r, c, v, lambda i, j: lw[i, j], 200_000, np.random.default_rng(seed + 1), False, carry)
        before = sorted((x, round(y, 12)) for x, y in zip((r, c)[side], v))
        after = sorted((x, round(y, 12)) for x, y in zip((R, C)[side], V))
        same_degrees = (np.bincount(R, minlength=30) == np.bincount(r, minlength=30)).all() and \
                       (np.bincount(C, minlength=40) == np.bincount(c, minlength=40)).all()
        out[carry] = {"values_kept_on_side": before == after, "tie_counts_kept": bool(same_degrees),
                      "retained_share": float(np.isin(R * 40 + C, r * 40 + c).mean()), "accepted": st["accepted"]}
    return out


def c1():
    rng = np.random.default_rng(11)
    res = []
    sA = enumerate_bipartite([2, 2, 1], [2, 1, 1, 1])
    res.append(c1_case("bipartite 3x4, rows (2,2,1), cols (2,1,1,1)", sA, rng.lognormal(0, 1, (3, 4)), False))
    sB = enumerate_bipartite([1, 1, 1, 1, 1], [2, 2, 1])
    res.append(c1_case("journal-like 5x3, rows all 1, cols (2,2,1)", sB, rng.lognormal(0, 1, (5, 3)), False))
    Wu = rng.lognormal(0, 1, (6, 6)); Wu = (Wu + Wu.T) / 2
    sC = enumerate_undirected([2, 2, 2, 2, 1, 1])
    res.append(c1_case("undirected 6 nodes, degrees (2,2,2,2,1,1)", sC, Wu, True))
    return {"cases": res, "carry": c1_carry()}


# --------------------------------------------------------------------------------------------- shared
def truth_P(ws, ap):
    from fit.planted_offdiag import fitted_truth
    from fit import measures as M
    from fit import data as D
    U, Z, src = fitted_truth(ws, 4, ap)
    trial = D.fit_data(D.Build(), ap, group=0)
    rel = {td.name: (td.row_facet, td.col_facet) for td in trial}
    wm = M.weighted_memberships(U, Z, rel)
    return {f: wm[f]["P"] for f in wm}, trial


def wc_share(P, a, b, r, c):
    """Within-community tie share: mean over ties of Σ_k p_ik q_jk (owner-approved concept 3, 2026-12-11)."""
    return float(np.einsum("ik,ik->i", P[a][r], P[b][c]).mean())


def ties(o):
    return (np.concatenate([o.tie_row, o.hid_tie_row]).astype(np.int64),
            np.concatenate([o.tie_col, o.hid_tie_col]).astype(np.int64),
            np.concatenate([o.tie_val, o.hid_tie_val]))


# --------------------------------------------------------------------------------------------- C2 / C4 worker
def gen(args):
    ap, ws, arm = args
    from fit.planted_offdiag import make_world
    spec = {"truth": "fitted", "world_seed": ws, "link_relation": "none", "rho": 0.0, "density": 1.0, "K": 4,
            "approach": ap}
    if arm != "W0":
        spec.update({"degrees": "real", "values": "real" if arm == "W2" else "count"})
    t0 = time.time()
    rds, _, _, info = make_world(spec)
    secs = time.time() - t0
    P, trial = truth_P(ws, ap)
    trial = {t.name: t for t in trial}
    out = {"approach": ap, "world": ws, "arm": arm, "seconds": secs, "relations": {}}
    for rd in rds:
        td = trial[rd.name]
        r, c, v = ties(rd); r0, c0, v0 = ties(td)
        M = max(rd.shape) + 1
        e = {"ties_world": int(len(r)), "ties_real": int(len(r0)),
             "row_counts_equal": bool((np.bincount(r, minlength=rd.shape[0]) == np.bincount(r0, minlength=rd.shape[0])).all()),
             "col_counts_equal": bool((np.bincount(c, minlength=rd.shape[1]) == np.bincount(c0, minlength=rd.shape[1])).all()),
             "retained_real_tie_share": float(np.isin(r * M + c, r0 * M + c0).mean()),
             "wc_share_world": wc_share(P, rd.row_facet, rd.col_facet, r, c),
             "wc_share_real": wc_share(P, rd.row_facet, rd.col_facet, r0, c0),
             "loc_hash": int(np.bitwise_xor.reduce(np.sort(r * M + c) * 2654435761 % (1 << 61)))}
        if arm == "W2" and rd.name != "article_journal":   # damped side's value totals world / real (before scaling)
            from fit.degree_worlds import CARRY
            side = CARRY[rd.name]
            idx, idx0, n = (r, r0, rd.shape[0]) if side in ("row", "endpoint") else (c, c0, rd.shape[1])
            sw = np.bincount(idx, weights=v, minlength=n); s0 = np.bincount(idx0, weights=v0, minlength=n)
            k = s0 > 0
            q = (sw[k] / sw[k].sum()) / (s0[k] / s0[k].sum())
            e["damped_side_value_total_ratio"] = {"side": side, "median": float(np.median(q)),
                                                  "q10": float(np.quantile(q, 0.1)), "q90": float(np.quantile(q, 0.9)),
                                                  "max_abs_dev": float(np.abs(q - 1).max())}
        if "degree_chain" in info:
            ch = info["degree_chain"][rd.name]
            e["chain"] = {k2: ch[k2] for k2 in ("proposals", "accepted", "rejected_structural", "rejected_weight",
                                                 "retained_real_tie_share")}
        out["relations"][rd.name] = e
    return out


# --------------------------------------------------------------------------------------------- C3 worker
def mix(args):
    ap, ws, name, sweeps = args
    from fit import data as D
    from fit.planted_offdiag import fitted_truth, calibrate_scale
    from fit.degree_worlds import draw_relation, real_ties
    U, Z, _ = fitted_truth(ws, 4, ap)
    P, trial = truth_P(ws, ap)
    td = next(t for t in trial if t.name == name)
    a, b = td.row_facet, td.col_facet
    z = Z[name]
    missing = np.nonzero(~td.obs_row_mask)[0]
    ua = U[a].copy(); ua[missing] = 0.0
    rs = int(1_000 * ws + sum(map(ord, name)))
    s = None if name == "article_journal" else calibrate_scale(ua, z, U[b], len(td.tie_row) + len(td.hid_tie_row), rs,
                                                               same_facet=td.diag_masked)
    r0, c0, _ = real_ties(td)
    M = max(td.shape) + 1
    und = bool(td.diag_masked)
    kk = (lambda x, y: np.minimum(x, y) * M + np.maximum(x, y)) if und else (lambda x, y: x * M + y)
    K0 = kk(r0, c0)
    def track(R, C):
        R = np.asarray(R); C = np.asarray(C)
        return (float(np.isin(kk(R, C), K0).mean()), wc_share(P, a, b, R, C))
    n = len(r0)
    out = {"approach": ap, "world": ws, "relation": name, "ties": int(n), "scale": s,
           "real": {"wc_share": wc_share(P, a, b, r0, c0)}}
    for chain, uni in (("A_real_start", 0), ("B_randomised_start", 20)):
        t0 = time.time()
        _, _, _, info = draw_relation(td, ua, z, U[b], s, sweeps, "real", 50_000 + rs + (7 if uni else 0),
                                      track=track, every=n, uniform_sweeps=uni)
        out[chain] = {"trace_retained": [x[0] for x in info["trace"]], "trace_wc": [x[1] for x in info["trace"]],
                      "accepted_share": info["accepted"] / info["proposals"], "seconds": time.time() - t0}
    return out


def summary():
    """Tables for the report: C2 (tie counts), C4 (W0 vs W1 / W2), C3 (mixing)."""
    lines = []
    R = json.load(open(f"{OUT}/checks_c2_c4.json"))
    ok = all(e["row_counts_equal"] and e["col_counts_equal"] for x in R if x["arm"] != "W0" for e in x["relations"].values())
    same_loc = all(next(y for y in R if y["approach"] == x["approach"] and y["world"] == x["world"] and y["arm"] == "W1")
                   ["relations"][n]["loc_hash"] == e["loc_hash"]
                   for x in R if x["arm"] == "W2" for n, e in x["relations"].items())
    lines.append(f"C2: all tie counts equal (W1, W2): {ok}; W1 and W2 share tie locations: {same_loc}")
    lines.append("seconds per world: " + ", ".join(f"{x['arm']} ap{x['approach']} w{x['world']} {x['seconds']:.0f}" for x in R))
    for ap in (1, 2):
        names = list(next(x for x in R if x["approach"] == ap)["relations"])
        for n in names:
            g = lambda arm, k: [x["relations"][n][k] for x in R if x["approach"] == ap and x["arm"] == arm]
            real = g("W0", "wc_share_real")
            row = (f"ap{ap} {n:20s} wc real {np.mean(real):.3f} | W0 {np.mean(g('W0','wc_share_world')):.3f} "
                   f"[{min(g('W0','wc_share_world')):.3f}, {max(g('W0','wc_share_world')):.3f}] | W2 "
                   f"{np.mean(g('W2','wc_share_world')):.3f} [{min(g('W2','wc_share_world')):.3f}, {max(g('W2','wc_share_world')):.3f}]"
                   f" | retained W0 {np.mean(g('W0','retained_real_tie_share')):.3f} W2 {np.mean(g('W2','retained_real_tie_share')):.3f}"
                   f" | ties W0/real {np.mean(g('W0','ties_world'))/np.mean(g('W0','ties_real')):.3f}")
            ch = g("W2", "chain")
            if ch and ch[0]:
                row += f" | acc {np.mean([c['accepted']/c['proposals'] for c in ch]):.3f}"
            dv = g("W2", "damped_side_value_total_ratio") if n != "article_journal" else []
            if dv and dv[0]:
                row += f" | W2 damped-side value ratio med {np.mean([d['median'] for d in dv]):.3f} q10-q90 {np.mean([d['q10'] for d in dv]):.3f}-{np.mean([d['q90'] for d in dv]):.3f}"
            lines.append(row)
    if os.path.exists(f"{OUT}/checks_c3.json"):
        for x in json.load(open(f"{OUT}/checks_c3.json")):
            a, b = x["A_real_start"], x["B_randomised_start"]
            pick = lambda t: [t[i] for i in (0, 10, 25, 50, 75, 100) if i < len(t)]
            lines.append(f"C3 ap{x['approach']} {x['relation']:20s} real wc {x['real']['wc_share']:.3f}; "
                         f"A retained {['%.3f' % v for v in pick(a['trace_retained'])]} wc {['%.3f' % v for v in pick(a['trace_wc'])]}; "
                         f"B retained {['%.3f' % v for v in pick(b['trace_retained'])]} wc {['%.3f' % v for v in pick(b['trace_wc'])]}; "
                         f"sec {a['seconds']:.0f}/{b['seconds']:.0f}")
    txt = "\n".join(lines)
    open(f"{OUT}/checks_summary.log", "w").write(txt + "\n")
    print(txt)


def main(which):
    from multiprocessing import Pool
    os.makedirs(OUT, exist_ok=True)
    if which == "c1":
        res = c1()
        json.dump(res, open(f"{OUT}/checks_c1.json", "w"), indent=1)
        for x in res["cases"]:
            print(json.dumps(x))
        print(json.dumps(res["carry"]))
    elif which == "c2c4":
        tasks = [(ap, ws, arm) for ap in (1, 2) for ws in (1, 2, 3) for arm in ("W0", "W1", "W2")]
        with Pool(len(tasks)) as pool:
            res = pool.map(gen, tasks, chunksize=1)
        json.dump(res, open(f"{OUT}/checks_c2_c4.json", "w"), indent=1)
        print("done", len(res))
    elif which == "summary":
        summary()
    elif which == "c3":
        from fit import data as D
        tasks = [(ap, 1, t.name, 100) for ap in (1, 2) for t in D.fit_data(D.Build(), ap, group=0)]
        with Pool(len(tasks)) as pool:
            res = pool.map(mix, tasks, chunksize=1)
        json.dump(res, open(f"{OUT}/checks_c3.json", "w"), indent=1)
        print("done", len(res))


if __name__ == "__main__":
    main(sys.argv[1])
