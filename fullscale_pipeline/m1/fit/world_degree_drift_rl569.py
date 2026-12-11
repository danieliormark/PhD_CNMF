# RL-569 (2026-12-11): how far do the no-link worlds' tie counts stray from the real ones? Regenerates world 1 of each
# approach with make_world (deterministic; no fit) and compares, per entity, its tie count over all relations (visible +
# hidden) in the world with the real count, by real tie-count band. Also: in the real data, does the weight per tie fall
# with the entity's tie count (degree damping of the values)? Output: fit/results/stage2/world_degree_drift_rl569.json.
import json, os
import numpy as np
from . import data as D
from .planted_offdiag import make_world

BANDS = [(1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)]


def run(ap, ws=1):
    trial = {t.name: t for t in D.fit_data(D.Build(), ap, group=0)}
    rds, _, _, _ = make_world({"truth": "fitted", "world_seed": ws, "link_relation": "none", "rho": 0.0,
                               "density": 1.0, "K": 4, "approach": ap})
    real, world = {}, {}
    for rd in rds:
        td = trial[rd.name]
        for side, fac, n in (("row", rd.row_facet, rd.shape[0]), ("col", rd.col_facet, rd.shape[1])):
            cat = lambda o: np.concatenate([getattr(o, f"tie_{side}"), getattr(o, f"hid_tie_{side}")])
            real[fac] = real.get(fac, 0) + np.bincount(cat(td), minlength=n)
            world[fac] = world.get(fac, 0) + np.bincount(cat(rd), minlength=n)
    out = {"bands": {}, "weight_per_tie_vs_ties": {}}
    for fac in real:
        r, w = real[fac], world[fac]; m = r > 0
        for lo, hi in BANDS:
            b = m & (r >= lo) & (r <= hi)
            if b.sum() < 10:
                continue
            q = w[b] / r[b]
            out["bands"][f"{fac} {lo}-{hi if hi < 10 ** 9 else '+'}"] = {
                "n": int(b.sum()), "ratio_median": float(np.median(q)), "ratio_q10": float(np.quantile(q, 0.1)),
                "ratio_q90": float(np.quantile(q, 0.9)), "share_zero_world_ties": float(np.mean(w[b] == 0))}
    for name, td in trial.items():
        v = np.concatenate([td.tie_val, td.hid_tie_val])
        for side in ("row", "col"):
            idx = np.concatenate([getattr(td, f"tie_{side}"), getattr(td, f"hid_tie_{side}")])
            n = np.bincount(idx); s = np.bincount(idx, weights=v); k = n > 0
            if np.ptp(n[k]) == 0:
                continue
            out["weight_per_tie_vs_ties"][f"{name} {side}"] = float(np.corrcoef(np.log(n[k]), np.log(s[k] / n[k]))[0, 1])
    return out


if __name__ == "__main__":
    res = {f"approach_{ap}": run(ap) for ap in (1, 2)}
    os.makedirs("fit/results/stage2", exist_ok=True)
    json.dump(res, open("fit/results/stage2/world_degree_drift_rl569.json", "w"), indent=1)
    for ap, r in res.items():
        print(ap)
        for k, v in r["bands"].items():
            print(f"  {k:22s} n={v['n']:6d} world/real median {v['ratio_median']:.2f} [q10 {v['ratio_q10']:.2f}, q90 {v['ratio_q90']:.2f}] zero {v['share_zero_world_ties']:.2f}")
        for k, v in r["weight_per_tie_vs_ties"].items():
            print(f"  corr(log ties, log weight per tie) {k:24s} {v:+.2f}")
