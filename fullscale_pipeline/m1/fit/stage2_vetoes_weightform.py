# Gate, ghost and tie-alignment vetoes under the summed-size column weight (owner 2026-12-03: "yes, re-run them with
# summed size and the seed-noise yardstick"; RL-478). The same group checks as fit/aggregate.group_checks (unchanged code;
# the column-weight form is chosen by the environment variable M1_WEIGHT_FORM, fit/measures.weighted_memberships) for the
# stage-2 cells of fit/stage2_readings.CELLS (approach 1 K 4/5/6, approach 2 K 4/5/6/9; J* at each K's r*; 10 groups ×
# 5 seeds). Run once with M1_WEIGHT_FORM=squared (must reproduce the stage-2 aggregation) and once with summed.
# Usage (fullscale_pipeline/m1): M1_WEIGHT_FORM=summed PYTHONPATH=. python -m fit.stage2_vetoes_weightform --out ... --workers 10
import os
os.environ.setdefault("M1_ALIGNED", "0")
import argparse, json
from multiprocessing import Pool
import numpy as np
from .stage2_readings import stage2_cells, CELLS


def unit(task):
    a, K, r, g, dirs = task
    import scipy.sparse as sp
    from . import data as D
    from .aggregate import load_fit, group_checks
    build = D.Build(D.BUILD)
    W = sp.load_npz(build.path + "W_child_child.npz")
    W_has_tie = (np.diff(W.tocsr().indptr) > 0).astype(int)
    rd_ca = next(rd for rd in D.fit_data(build, a, group=g) if rd.name == "child_article")
    fits = sorted([load_fit(d) for d in dirs], key=lambda f: f["job"]["seed"])
    gc, _ = group_checks(fits, rd_ca, W_has_tie)
    keep = ("seeds", "convergence_fails", "gate_fails", "ghost_fails", "alignment_fails", "stability", "alignment")
    out = {k: gc.get(k) for k in keep}
    if "per_fit_reading" in gc:
        out["per_fit_reading"] = {k: gc["per_fit_reading"][k] for k in ("gate_fails", "ghost_fails", "alignment_fails", "stability")}
    return {"approach": a, "K": K, "group": g, "form": os.environ.get("M1_WEIGHT_FORM", "squared"), **out}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--only", help="a:K:group, for a test")
    a = ap.parse_args()
    ts = stage2_cells()
    if a.only:
        x, K, g = map(int, a.only.split(":")); ts = [t for t in ts if (t[0], t[1], t[3]) == (x, K, g)]
    print(len(ts), "tasks; form", os.environ.get("M1_WEIGHT_FORM", "squared"), flush=True)
    with Pool(a.workers) as p:
        units = []
        for u in p.imap_unordered(unit, ts):
            units.append(u); print(f"  approach {u['approach']} K {u['K']} group {u['group']} ({len(units)}/{len(ts)})", flush=True)
    units.sort(key=lambda u: (u["approach"], u["K"], u["group"]))
    json.dump({"cells_run": {str(k): v for k, v in CELLS.items()}, "per_group": units}, open(a.out, "w"), indent=1, default=float)
    print("written", a.out)


if __name__ == "__main__":
    main()
