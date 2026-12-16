# Study B (no genre hyperedges) against study A at stage 4 (RL-669). Specification, written before any study-B stage-4 result:
# plans/ticket107_layer2/study_B_stage4_spec.md. Saved fits only. Measures as decided for stage 4 (fit/stage4_analysis.py): whole-solution
# distance d = 1 - min normalised purity over matched facets (journals excluded) and communities; chance-adjusted Track A; share of
# entities with another main community; L - M. Entities: those present AND active (>= 1 tie) in both studies (hyperedges by identity).
# Compared per approach: A reported vs B reported; A reported vs other A main-mode seeds (yardstick); B reported vs other B seeds of its
# mode; all A-mode x B-mode cross pairs. No entity names are printed or stored.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.study_AB_stage4 --workers 12 --out fit/results/stage4_B/study_AB.json
#   --self-test compares study A with itself (d of identical fits = 0; d within A = the stage-4 values when no entity is left out)
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, glob, json
from multiprocessing import get_context
import numpy as np
from . import data as D, measures as M
from .aggregate import load_fit, load_UZ, _rds_of
from .stage4_analysis import norm_purity, joint_perm, qd, COVERAGE_C
from .stage2_dc_coherence import pair_sets, readings

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/"
STUDY = {"A": ("stage4", "fit/results/stage4/stage4_analysis.json", D.BUILD_A), "B": ("B_stage4", "fit/results/stage4_B/stage4_analysis.json", D.BUILD_B)}
KEY = {"article": "articles", "author": "persons", "organisation": "organisations", "journal": "journals", "child": "children", "parent": "parents"}
G = {}


def load_one(d):
    f = load_fit(d); U, Z = load_UZ(d)
    wm = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
    return f["job"]["approach"], f["job"]["seed"], wm, M.entity_coverage(U, Z, _rds_of(f["job"]))


def restrict(wm, idx):
    return {f: {"P": wm[f]["P"][i], "Y": wm[f]["Y"][i], "mass": wm[f]["mass"][i], "w": wm[f]["w"]} for f, i in idx.items()}


def compare(task):
    s1, i, s2, j = task; w1, w2 = G["W"][s1][i], G["W"][s2][j]; MF = [f for f in sorted(w1) if f != "journal"]
    perm = joint_perm(w1, w2, MF); out = {"purity": {}, "main_differs": {}}
    for f in sorted(w1):
        P, Q = w1[f]["P"], w2[f]["P"][:, perm]
        out["purity"][f] = norm_purity(P, Q)[0].tolist(); out["main_differs"][f] = float((P.argmax(1) != Q.argmax(1)).mean())
    out["d"] = 1 - min(min(out["purity"][f]) for f in MF); out["perm"] = perm.tolist()
    FA = sorted(w1); rng = np.random.default_rng([9, i, j]); r = M.track_pair(w1, w2, G["pl"], FA); c = M.track_pair(w1, M._shuffled(w2, rng), G["pl"], FA)
    adj = lambda x, y: (x - y) / (1 - y)
    out["A"] = adj(r["A_model"], c["A_model"]); out["A_facet"] = {f: adj(r["A"][f], c["A"][f]) for f in FA}
    return out


def lm(task):
    s, i = task; P = G["Part"][s][i]; n = G["n"]; N = n * (n - 1) / 2; out = {}
    for ps, S in G["sets"].items():
        for e, rs in S.items():
            x = readings(P, n, *rs); share = x["pairs"] / N; out[f"{e}|pairs of {ps}"] = x["uniform"]["excess"] / (1 - share)
    return s, i, out


def summ(L):
    return {"n": len(L), "d": qd([x["d"] for x in L]), "d_max": max(x["d"] for x in L), "share_d_le_0.5": float(np.mean([x["d"] <= .5 for x in L])),
            "A": qd([x["A"] for x in L]), "A_facet": {f: qd([x["A_facet"][f] for x in L]) for f in L[0]["A_facet"]},
            "main_differs": {f: qd([x["main_differs"][f] for x in L]) for f in L[0]["main_differs"]}}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=12); ap.add_argument("--out", required=True); ap.add_argument("--self-test", action="store_true")
    a_ = ap.parse_args(); st = dict(STUDY)
    if a_.self_test: st["B"] = st["A"]
    idx = {s: json.load(open(v[2] + "index.json")) for s, v in st.items()}; ctx = get_context("fork"); R = {"self_test": a_.self_test}
    fits = {}
    for s, (stage, _, _) in st.items():
        with ctx.Pool(a_.workers) as p: L = p.map(load_one, sorted(os.path.dirname(x) for x in glob.glob(ROOT + stage + "/*/measures.json")))
        fits[s] = {a: {sd: (w, c) for ap_, sd, w, c in L if ap_ == a} for a in (1, 2)}
    for a in (1, 2):
        rep = {s: json.load(open(v[1])) for s, v in st.items()}
        modes = {s: [c["seeds"] for c in rep[s]["step2"][str(a)]["clusters"] if c["size"] >= 5] for s in st}
        seed = {s: rep[s]["step3"][str(a)]["reported_model"]["seed"] for s in st}
        main_ = {s: next(m for m in modes[s] if seed[s] in m) for s in st}
        rds, act = {}, {}
        for s in st:
            from .aggregate import load_fit as lf
            j = lf(next(os.path.dirname(x) for x in glob.glob(ROOT + st[s][0] + "/*/measures.json") if json.load(open(os.path.dirname(x) + "/spec.json"))["job"]["approach"] == a))["job"]
            rds[s] = {rd.name: rd for rd in _rds_of(j)}; act[s] = {}
            for rd in rds[s].values():
                for f, ii, n in ((rd.row_facet, rd.tie_row, rd.shape[0]), (rd.col_facet, rd.tie_col, rd.shape[1])):
                    act[s].setdefault(f, np.zeros(n, bool))[ii] = True
        FA = sorted(act["A"]); sel = {"A": {}, "B": {}}; ent = {}
        for f in FA:
            pa = {x if isinstance(x, (str, int)) else json.dumps(x): i for i, x in enumerate(idx["A"][KEY[f]])}; keyb = [x if isinstance(x, (str, int)) else json.dumps(x) for x in idx["B"][KEY[f]]]
            pr = [(pa[x], i) for i, x in enumerate(keyb) if x in pa]; ok = [(i, j) for i, j in pr if act["A"][f][i] and act["B"][f][j]]
            sel["A"][f], sel["B"][f] = (np.array(v) for v in zip(*ok)); ent[f] = {"A": len(pa), "B": len(keyb), "shared": len(pr), "shared_active": len(ok)}
        cov = {s: M.covered_entities([c for _, c in fits[s][a].values()], COVERAGE_C) for s in st}
        G["pl"] = {f: cov["A"][f][sel["A"][f]] & cov["B"][f][sel["B"][f]] for f in FA}
        G["W"] = {s: {sd: restrict(w, sel[s]) for sd, (w, _) in fits[s][a].items()} for s in st}
        sa, sb = seed["A"], seed["B"]; other = [m for m in modes["A"] if sa not in m]
        with ctx.Pool(a_.workers) as p:
            run = lambda T: p.map(compare, T, chunksize=8)
            med = run([("A", sa, "B", sb)])[0]
            blk = {"A_reported_vs_A_main": summ(run([("A", sa, "A", x) for x in main_["A"] if x != sa])),
                   "B_reported_vs_B_main": summ(run([("B", sb, "B", x) for x in main_["B"] if x != sb])),
                   "A_reported_vs_B_main": summ(run([("A", sa, "B", x) for x in main_["B"]])),
                   "cross_main": summ(run([("A", x, "B", y) for x in main_["A"] for y in main_["B"]]))}
            for k, m in enumerate(other): blk[f"A_other_mode_{k + 1}_vs_B_reported"] = summ(run([("A", x, "B", sb) for x in m])); blk[f"A_reported_vs_A_other_mode_{k + 1}"] = summ(run([("A", sa, "A", x) for x in m]))
            for k, m in enumerate([m for m in modes["B"] if sb not in m]): blk[f"A_reported_vs_B_other_mode_{k + 1}"] = summ(run([("A", sa, "B", x) for x in m]))
        G["Part"] = {s: {sd: w["article"]["P"] for sd, (w, _) in fits[s][a].items()} for s in st}; G["sets"] = {}
        for s in st: G["n"], S = pair_sets(rds[s], a); G["sets"][s] = S if s == "A" else {"idea": S["idea"]}
        with ctx.Pool(a_.workers) as p: L = p.map(lm, [(s, sd) for s in st for sd in main_[s]], chunksize=4)
        coh = {e: {s: qd([o[e] for s_, _, o in L if s_ == s]) for s in st} for e in L[0][2]}
        R[f"approach_{a}"] = {"reported_seed": seed, "modes": {s: [len(m) for m in modes[s]] for s in st}, "entities": ent, "placed": {f: int(v.sum()) for f, v in G["pl"].items()},
                              "A_reported_vs_B_reported": med, "distributions": blk, "L_minus_M": coh, "idea_pairs": {s: len(G["sets"][s]["idea"][0]) for s in st}}
        x = R[f"approach_{a}"]; print(f"approach {a}: reported {seed}, modes {x['modes']}, d(A rep, B rep) {med['d']:.3f}, A_adj {med['A']:.3f}")
        for k, v in blk.items(): print(f"   {k}: n {v['n']} d mean {v['d']['mean']:.3f} max {v['d_max']:.3f} share <= 0.5 {v['share_d_le_0.5']:.2f}; A_adj {v['A']['mean']:.3f}; main differs " + ", ".join(f"{f} {q['mean']:.2f}" for f, q in v["main_differs"].items()))
        for e, v in coh.items(): print(f"   L-M {e}: A {v['A']['mean']:.4f} (SD {v['A']['sd']:.4f})  B {v['B']['mean']:.4f} (SD {v['B']['sd']:.4f})")
    json.dump(R, open(a_.out, "w"), indent=1)


if __name__ == "__main__":
    main()
