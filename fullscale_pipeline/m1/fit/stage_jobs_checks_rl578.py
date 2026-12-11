# Checks for the code paths of the staged no-link yardstick (RL-578; owner 2026-12-11: "I approve your staged
# reccomendation ... once updated you can start constructing the job(s)"). No fits.
#  R1 regression: make_world without the new keys equals the code before RL-578 (scratch copy passed as --before) for W0
#     and W2 (world 2, article×article approach): ties, values, hidden cells, truth.
#  R2 holdout_group (stage 2): for one world, groups 0..2 — same world ties and values; hidden tie sets pairwise disjoint;
#     hidden-empty sets pairwise disjoint; sizes per group vs the default path.
#  R3 aa_values "rank" (option (b), RL-570): W2 article×article per-article value totals world / real (carry vs rank).
# Usage (fullscale_pipeline/m1): python -m fit.stage_jobs_checks_rl578 --before /path/planted_offdiag_before.py
#   --before-dw /path/degree_worlds_before.py  -> fit/results/degree_worlds/checks_rl578.log
import argparse, importlib.util, sys, time
import numpy as np
from fit import data as D
from fit import planted_offdiag as P

BASE = {"truth": "fitted", "world_seed": 2, "link_relation": "none", "rho": 0.0, "density": 1.0, "K": 4, "approach": 2,
        "start": "production"}
W2 = dict(BASE, degrees="real", values="real")


def load_before(path, dw_path):
    spec = importlib.util.spec_from_file_location("fit.degree_worlds_before", dw_path)
    dw = importlib.util.module_from_spec(spec); spec.loader.exec_module(dw)
    src = open(path).read().replace("from .degree_worlds import draw_relation", "from fit.degree_worlds_before import draw_relation")
    sys.modules["fit.degree_worlds_before"] = dw
    mod = type(sys)("fit.planted_offdiag_before"); mod.__package__ = "fit"
    exec(compile(src, path, "exec"), mod.__dict__)
    return mod


def same(a, b):
    ra, Ua, Za, _ = a; rb, Ub, Zb, _ = b
    ok = True
    for x, y in zip(ra, rb):
        for f in ("tie_row", "tie_col", "tie_val", "hid_tie_row", "hid_tie_col", "hid_tie_val", "hid_empty_row", "hid_empty_col"):
            ok &= np.array_equal(getattr(x, f), getattr(y, f))
    ok &= all(np.array_equal(Ua[f], Ub[f]) for f in Ua) and all(np.array_equal(Za[r], Zb[r]) for r in Za)
    return bool(ok)


def keyset(r, c, m):
    return set((np.asarray(r, np.int64) * m + np.asarray(c, np.int64)).tolist())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--before", required=True); ap.add_argument("--before-dw", required=True)
    a = ap.parse_args()
    out = []; build = D.Build()
    old = load_before(a.before, a.before_dw)
    for name, spec in (("W0", BASE), ("W2", W2)):
        t0 = time.time(); same_ = same(P.make_world(dict(spec), build), old.make_world(dict(spec), build))
        out.append(f"R1 {name}: new code without new keys == code before RL-578: {same_}  ({time.time() - t0:.0f} s)")
    worlds = {h: P.make_world(dict(BASE, holdout_group=h), build) for h in (0, 1, 2)}
    dflt = P.make_world(dict(BASE), build)
    for i, rd0 in enumerate(worlds[0][0]):
        m = rd0.shape[1]
        allt = [keyset(np.r_[w[0][i].tie_row, w[0][i].hid_tie_row], np.r_[w[0][i].tie_col, w[0][i].hid_tie_col], m) for w in worlds.values()]
        hid = [keyset(w[0][i].hid_tie_row, w[0][i].hid_tie_col, m) for w in worlds.values()]
        emp = [keyset(w[0][i].hid_empty_row, w[0][i].hid_empty_col, m) for w in worlds.values()]
        dis = all(not (hid[x] & hid[y]) for x in range(3) for y in range(x + 1, 3))
        dise = all(not (emp[x] & emp[y]) for x in range(3) for y in range(x + 1, 3))
        out.append(f"R2 {rd0.name:20s} same ties across groups {allt[0] == allt[1] == allt[2]}; hidden ties per group "
                   f"{[len(h) for h in hid]} (default {len(dflt[0][i].hid_tie_row)}), disjoint {dis}; hidden empty "
                   f"{[len(e) for e in emp]} (default {len(dflt[0][i].hid_empty_row)}), disjoint {dise}")
    real = {td.name: td for td in D.fit_data(build, 2, group=0)}
    td = real["article_article"]
    rv = np.bincount(np.r_[td.tie_row, td.hid_tie_row], np.r_[td.tie_val, td.hid_tie_val], minlength=td.shape[0])
    for opt in ("carry", "rank"):
        w = P.make_world(dict(W2, aa_values=opt), build)
        rd = next(x for x in w[0] if x.name == "article_article")
        wv = np.bincount(np.r_[rd.tie_row, rd.hid_tie_row], np.r_[rd.tie_val, rd.hid_tie_val], minlength=rd.shape[0]) * rd.fro
        rr = rv                                       # carried values are the real fold values on the real data's scale
        k = rr > 0; q = wv[k] / rr[k]
        out.append(f"R3 article×article W2 values {opt}: per-article value total world / real median {np.median(q):.2f} "
                   f"[q10 {np.quantile(q, .1):.2f}, q90 {np.quantile(q, .9):.2f}]")
    txt = "\n".join(out); print(txt)
    open("fit/results/degree_worlds/checks_rl578.log", "w").write(txt + "\n")


if __name__ == "__main__":
    main()
