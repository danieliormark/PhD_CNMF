# Noise-matched check of reading (i) (RL-470, 2026-12-03; prompted by the owner's request for a proper explanation of (i)).
# The replicate yardstick of fit/stage2_k_readings.py measures K_s's seed noise only; finer fits are noisier themselves.
# Here a finer fit a is mapped (a) onto a K_s fit c and (b) onto another finer fit b merged into c's communities (each of
# b's communities given wholesale to its main parent in c) — both targets have K_s communities. If the finer K had a
# consistent cut of its own, a would nest better into merged b than into c; if its lower nesting into K_s is its own seed
# noise, the two are equal. Nesting is chance-adjusted per target (shuffled articles of a), since merging makes target
# sizes more unequal and raises chance. All K_s fits c × ordered pairs (a, b) of a group; mean ± SE over 10 groups.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/stage2_merged_check.py fit/results/stage2/stage2_merged_check.json
import os, sys, json, math
os.environ["M1_ALIGNED"]="0"
sys.path.insert(0, "/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1")
import numpy as np
from collections import defaultdict
from multiprocessing import Pool
from fit.stage2_readings import stage2_cells
from fit.stage2_k_readings import load_group, nest

def merged(Pb, Pc):
    """Fine fit b merged into Pc's communities by each fine community's main parent in c."""
    O = Pc.T @ Pb; par = O.argmax(0)
    A = np.zeros((Pb.shape[1], Pc.shape[1])); A[np.arange(Pb.shape[1]), par] = 1
    return Pb @ A

def unit(t):
    a, g, cells = t
    F = {K: load_group(ds) for K, ds in cells.items() if K in (4, 5, 6)}
    rng = np.random.default_rng([a, g, 8])
    out = {}
    for Ks, Kl in ((4, 5), (4, 6)):
        rows = defaultdict(list)
        for c in F[Ks]:
            Pc = c["P"]["article"]
            for x in F[Kl]:
                for y in F[Kl]:
                    if x["seed"] == y["seed"]: continue
                    Pa, Pb = x["P"]["article"], y["P"]["article"]
                    Mb = merged(Pb, Pc)
                    rows["into_K4"].append(nest(Pc, Pa)[0]["nesting"])
                    rows["into_merged"].append(nest(Mb, Pa)[0]["nesting"])
                    rows["mixed_into_K4"].append(nest(Pc, Pa)[0]["mixed_share"])
                    rows["mixed_into_merged"].append(nest(Mb, Pa)[0]["mixed_share"])
                    sh = Pa[rng.permutation(len(Pa))]
                    cm, ck = nest(Mb, sh)[0], nest(Pc, sh)[0]
                    rows["chance_merged"].append(cm["nesting"]); rows["chance_K4"].append(ck["nesting"])
                    rows["chance_mixed_merged"].append(cm["mixed_share"]); rows["chance_mixed_K4"].append(ck["mixed_share"])
        out[f"{Ks}-{Kl}"] = {k: float(np.mean(v)) for k, v in rows.items()}
    return a, g, out

if __name__ == "__main__":
    by = defaultdict(dict)
    for x, K, r, g, ds in stage2_cells():
        by[(x, g)][K] = ds
    with Pool(10) as p:
        res = p.map(unit, [(x, g, c) for (x, g), c in sorted(by.items())])
    json.dump(res, open(sys.argv[1], "w"))
    for a in (1, 2):
        for pr in ("4-5", "4-6"):
            R = [o[pr] for x, g, o in res if x == a]
            adj = lambda r, x, c: (r[x] - r[c]) / (1 - r[c])
            d = np.array([adj(r, "into_merged", "chance_merged") - adj(r, "into_K4", "chance_K4") for r in R])
            f = lambda k: np.mean([r[k] for r in R])
            fa = lambda x, c: np.mean([adj(r, x, c) for r in R])
            print(f"approach {a} {pr}: into K4 {f('into_K4'):.3f} chance {f('chance_K4'):.3f} adj {fa('into_K4','chance_K4'):.3f} mixed {f('mixed_into_K4'):.2f} (chance {f('chance_mixed_K4'):.2f}) | into merged {f('into_merged'):.3f} chance {f('chance_merged'):.3f} adj {fa('into_merged','chance_merged'):.3f} mixed {f('mixed_into_merged'):.2f} (chance {f('chance_mixed_merged'):.2f}) | adj diff {d.mean():+.3f} ± {d.std(ddof=1)/math.sqrt(len(d)):.3f}")
