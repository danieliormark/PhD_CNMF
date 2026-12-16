# RL-670: for every study-B stage-4 fit, whole-solution distance d to study A's reference fits (approach 1: reported seed 97 and second-mode
# medoid 31; approach 2: reported seed 64), by study-B mode. Same d, same shared entities as fit/study_AB_stage4.py. Saved fits only.
# Usage: PYTHONPATH=. python -m fit.study_AB_matches --workers 12
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, glob, json
from multiprocessing import get_context
import numpy as np
from . import data as D
from .study_AB_stage4 import load_one, restrict, ROOT, STUDY, KEY, joint_perm, norm_purity
G = {}


def one(t):
    r, s = t; w1, w2 = G["A"][r], G["B"][s]; MF = [f for f in sorted(w1) if f != "journal"]; p = joint_perm(w1, w2, MF)
    return r, s, 1 - min(float(norm_purity(w1[f]["P"], w2[f]["P"][:, p])[0].min()) for f in MF)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=12); W = ap.parse_args().workers; ctx = get_context("fork"); out = {}
    k = lambda x: x if isinstance(x, (str, int)) else json.dumps(x)
    idx = {s: json.load(open(v[2] + "index.json")) for s, v in STUDY.items()}
    rep = json.load(open(STUDY["B"][1])); refs = {1: (97, 31), 2: (64,)}
    dirs = {s: [os.path.dirname(x) for x in glob.glob(ROOT + v[0] + "/*/measures.json")] for s, v in STUDY.items()}
    job = lambda d: json.load(open(d + "/spec.json"))["job"]
    dirs["A"] = [d for d in dirs["A"] if job(d)["seed"] in refs[job(d)["approach"]]]
    for s in dirs:
        with ctx.Pool(W) as p: dirs[s] = p.map(load_one, dirs[s])
    for a in (1, 2):
        sel = {"A": {}, "B": {}}
        for f in next(w for b, _, w, _ in dirs["A"] if b == a):
            pa = {k(x): i for i, x in enumerate(idx["A"][KEY[f]])}; pr = [(pa[k(x)], i) for i, x in enumerate(idx["B"][KEY[f]]) if k(x) in pa]
            sel["A"][f], sel["B"][f] = (np.array(v) for v in zip(*pr))
        for s in dirs: G[s] = {sd: restrict(w, sel[s]) for b, sd, w, _ in dirs[s] if b == a}
        with ctx.Pool(W) as p: L = p.map(one, [(r, s) for r in refs[a] for s in G["B"]])
        d = {r: {s: x for q, s, x in L if q == r} for r in refs[a]}; out[a] = {str(r): v for r, v in d.items()}
        for c in rep["step2"][str(a)]["clusters"]:
            print(a, "B mode", c["size"], "loss %", [round(x, 2) for x in c["loss_range_pct"]], {r: (round(np.mean([d[r][s] for s in c["seeds"]]), 3), round(min(d[r][s] for s in c["seeds"]), 3), sum(d[r][s] <= .5 for s in c["seeds"])) for r in refs[a]}, "(mean d, min d, fits with d<=0.5)")
        print(a, "B fits with d<=0.5 to any reference:", sum(min(d[r][s] for r in refs[a]) <= .5 for s in G["B"]))
    json.dump(out, open("fit/results/stage4_B/study_AB_matches.json", "w"))


if __name__ == "__main__":
    main()
