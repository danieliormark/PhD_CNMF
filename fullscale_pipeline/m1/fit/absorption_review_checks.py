# Checks (b) and (e) for the external review of the community-link absorption reading (ticket 107; RL-510 assessment;
# owner 2026-12-06: "I approve tests a-f as well as g-h"; RL-512). Saved fits only, no fitting.
#
# (b) Per-entity stationarity identity. Rescaling entity i's row of its factor matrix by a constant changes the training
#     loss by the w_r-weighted sum over i's relations of (reconstructed - data) tie weight over i's loss cells; the
#     lambda_child term does not contribute (membership shares are unchanged by rescaling a row). So at a stationary point
#         E_i = sum_{r in f} w_r ( sum_j xhat^(r)_ij - sum_j x^(r)_ij ) = 0   (sums over i's cells in Omega_r).
#     Read: |E_i| / S_i with S_i = sum_r w_r sum_j x^(r)_ij (entity's weighted data total), beside the per-relation
#     relative residual |res_r(i)| / x_r(i), per facet. Real stage-2 K-4 fits (100) and planted production fits.
# (e1) Off-diagonal core gradients. For relation r and core cell (k, l), the derivative of w_r loss_r is
#         w_r ( G_kl - H_kl ),  G_kl = sum_Omega a_ik b_jl,  H_kl = sum_visible (x_ij / xhat_ij) a_ik b_jl,
#     (a = row facet's factor matrix, b = column facet's). Read the scale-free gamma_kl = 1 - H_kl / G_kl: the
#     relative rate at which the loss falls (gamma < 0) or rises (gamma > 0) when Z_kl is raised; H/G is the mean
#     data-to-reconstruction ratio over the cells a community link k -> l would feed, weighted by a_ik b_jl. At a
#     stationary point gamma = 0 on cells above the positivity floor (the diagonal) and gamma >= 0 on cells at the floor.
#     Planted fits: gamma at the planted community-pair cells of the carrier (fitted numbering mapped to planted) vs the
#     carrier's other off-diagonal cells.
# (e2) Alignment match strength of the real fits (fit/align.py, aligned.json: share of each relation's tie weight on
#     matching community numbers after alignment).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.absorption_review_checks [--planted-stage planted_offdiag]
# RL-513: --planted-stage planted_offdiag_diag (h2, every core held diagonal) reads its maps from and writes to
# fit/results/<stage>/; --skip-real leaves out the real fits.
import os
os.environ.setdefault("M1_ALIGNED", "1")
import argparse, glob, json
from collections import defaultdict
from multiprocessing import Pool
import numpy as np

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
OUT = "fit/results/{stage}/absorption_review_checks"


def _hidden_obs(rd):
    hr, hc = np.asarray(rd.hid_row), np.asarray(rd.hid_col)
    if len(hr):
        k = rd.obs_row_mask[hr]; hr, hc = hr[k], hc[k]
    return hr, hc


def entity_residuals(U, Z, rd):
    """((row facet, reconstructed row totals over Omega, data row totals), (column facet, ..., ...))."""
    from .stage2_closure import xhat
    a, b = rd.row_facet, rd.col_facet; A, B, Zr = U[a], U[b], Z[rd.name]; obs = rd.obs_row_mask
    row_hat = np.where(obs, (A @ Zr) @ B.sum(0), 0.0)
    col_hat = (A[obs].sum(0) @ Zr) @ B.T
    hr, hc = _hidden_obs(rd)
    if len(hr):
        xh = xhat(U, Z, rd, hr, hc)
        row_hat -= np.bincount(hr, xh, len(row_hat)); col_hat -= np.bincount(hc, xh, len(col_hat))
    if rd.diag_masked:
        o = np.nonzero(obs)[0]; xd = xhat(U, Z, rd, o, o)
        row_hat[o] -= xd; col_hat[o] -= xd
    row_x = np.bincount(rd.tie_row, rd.tie_val, len(row_hat)); col_x = np.bincount(rd.tie_col, rd.tie_val, len(col_hat))
    return (a, row_hat, row_x), (b, col_hat, col_x)


def identity(U, Z, rds):
    E, S = defaultdict(lambda: 0.0), defaultdict(lambda: 0.0); per_rel = {}
    for rd in rds:
        for f, h, x in entity_residuals(U, Z, rd):
            E[f] = E[f] + rd.weight * (h - x); S[f] = S[f] + rd.weight * x
            m = x > 0
            per_rel.setdefault(f, {}).setdefault(rd.name, []).append(np.abs(h[m] - x[m]) / x[m])
    out = {}
    for f in E:
        m = S[f] > 0
        rel = np.abs(E[f][m]) / S[f][m]
        out[f] = {"entities": int(m.sum()), "imbalance_q50": float(np.median(rel)), "imbalance_q90": float(np.percentile(rel, 90)),
                  "imbalance_q99": float(np.percentile(rel, 99)),
                  "per_relation_residual_q50": {r: float(np.median(np.concatenate(v))) for r, v in per_rel[f].items()},
                  "per_relation_residual_q90": {r: float(np.percentile(np.concatenate(v), 90)) for r, v in per_rel[f].items()}}
    return out


def gamma(U, Z, rd):
    from .stage2_closure import xhat
    a, b = rd.row_facet, rd.col_facet; A, B = U[a], U[b]; obs = rd.obs_row_mask
    G = np.outer(A[obs].sum(0), B.sum(0))
    hr, hc = _hidden_obs(rd)
    if len(hr):
        G -= A[hr].T @ B[hc]
    if rd.diag_masked:
        o = np.nonzero(obs)[0]; G -= A[o].T @ B[o]
    r, c, v = rd.tie_row, rd.tie_col, rd.tie_val
    q = v / xhat(U, Z, rd, r, c)
    H = (A[r] * q[:, None]).T @ B[c]
    return 1 - H / G


def gamma_summary(g, Zr):
    K = len(g); off = ~np.eye(K, dtype=bool)
    return {"diag_abs_max": float(np.abs(np.diag(g)).max()), "offdiag_min": float(g[off].min()),
            "offdiag_negative": int((g[off] < -1e-3).sum()), "offdiag_max_Z": float(Zr[off].max())}


def unit_real(task):
    a, K, r_, grp, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    out = []
    for d in dirs:
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        rds = _rds_of(f["job"]); U, Z = load_UZ(d)
        al = json.load(open(d + "/aligned.json"))["match_strength_aligned"]
        out.append({"approach": a, "group": grp, "seed": f["job"]["seed"], "identity": identity(U, Z, rds),
                    "gamma": {rd.name: gamma_summary(gamma(U, Z, rd), Z[rd.name]) for rd in rds}, "match_strength": al})
    return out


def unit_planted(d):
    from .planted_offdiag import make_world
    spec = json.load(open(d + "/spec.json"))["job"]; w = spec["world"]
    z = np.load(d + "/UZ.npz")
    U = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("U__")}
    Z = {k[3:]: z[k].astype(np.float64) for k in z.files if k.startswith("Z__")}
    rds, Ut, Zt, info = make_world(w)
    o = {"world": w, "dir": d, "diagonal_cores": spec.get("diagonal_cores"), "identity": identity(U, Z, rds), "gamma": {}}
    maps = MAPS.get(d)
    for rd in rds:
        g = gamma(U, Z, rd); s = gamma_summary(g, Z[rd.name])
        if maps is not None and rd.name == w["link_relation"]:
            ia, ib = np.argsort(maps[rd.row_facet]), np.argsort(maps[rd.col_facet])   # planted k -> fitted column
            pl = [(0, 1), (1, 0), (2, 3), (3, 2)]
            s["planted_cells"] = [float(g[ia[k], ib[l]]) for k, l in pl]
            s["other_offdiag"] = [float(g[ia[k], ib[l]]) for k in range(4) for l in range(4) if k != l and (k, l) not in pl]
        o["gamma"][rd.name] = s
    return o


MAPS = {}


def main():
    global MAPS
    ap = argparse.ArgumentParser(); ap.add_argument("--planted-stage", default="planted_offdiag"); ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--skip-real", action="store_true")
    a = ap.parse_args()
    from .stage2_readings import stage2_cells
    out = OUT.format(stage=a.planted_stage)
    for x in json.load(open(f"fit/results/{a.planted_stage}/community_link_readings.json"))["per_fit"]:
        MAPS[x["dir"]] = {f: np.array(m) for f, m in x["maps"].items()}
    dirs = []
    for d in sorted(glob.glob(f"{ROOT}/{a.planted_stage}/*")):
        if not os.path.exists(d + "/measures.json"):
            continue
        w = json.load(open(d + "/spec.json"))["job"]["world"]
        if w["start"] == "production" and w["density"] == 1.0 and w.get("lambda_child") != 0:
            dirs.append(d)
    with Pool(a.workers) as p:
        real = [] if a.skip_real else [x for u in p.map(unit_real, stage2_cells({1: (4,), 2: (4,)})) for x in u]
        planted = p.map(unit_planted, dirs)
    log = []
    # (b)
    for nm, rows in (("real approach 1", [x for x in real if x["approach"] == 1]), ("real approach 2", [x for x in real if x["approach"] == 2]),
                     ("planted fitted", [x for x in planted if x["world"]["truth"] == "fitted"]),
                     ("planted synthetic", [x for x in planted if x["world"]["truth"] == "synthetic"])):
        if not rows:
            continue
        for f in sorted(rows[0]["identity"]):
            q50 = np.median([x["identity"][f]["imbalance_q50"] for x in rows]); q90 = np.median([x["identity"][f]["imbalance_q90"] for x in rows])
            pr = {r: np.median([x["identity"][f]["per_relation_residual_q50"][r] for x in rows]) for r in rows[0]["identity"][f]["per_relation_residual_q50"]}
            log.append(f"(b) {nm:<18} {f:<13} |E|/S median {q50:.4f}, q90 {q90:.4f} (medians over fits) | per-relation |res|/x median: "
                       + ", ".join(f"{r} {v:.3f}" for r, v in pr.items()))
    # (e1)
    for nm, rows in (("real approach 1", [x for x in real if x["approach"] == 1]), ("real approach 2", [x for x in real if x["approach"] == 2]),
                     ("planted fitted", [x for x in planted if x["world"]["truth"] == "fitted"]),
                     ("planted synthetic", [x for x in planted if x["world"]["truth"] == "synthetic"])):
        if not rows:
            continue
        for r in sorted(rows[0]["gamma"]):
            g = [x["gamma"][r] for x in rows]
            log.append(f"(e1) {nm:<18} {r:<20} diag |gamma| max {max(t['diag_abs_max'] for t in g):.4f}; off-diag gamma min "
                       f"{min(t['offdiag_min'] for t in g):.4f} (median of fit minima {np.median([t['offdiag_min'] for t in g]):.4f}); "
                       f"fits with a cell < -0.001: {sum(t['offdiag_negative'] > 0 for t in g)}/{len(g)}; max off-diag Z {max(t['offdiag_max_Z'] for t in g):.2e}")
    cells = defaultdict(list)
    for x in planted:
        w = x["world"]
        if w["rho"] > 0 and "planted_cells" in x["gamma"][w["link_relation"]]:
            cells[(w["truth"], w["link_relation"], w["rho"])].append(x["gamma"][w["link_relation"]])
    for k, v in sorted(cells.items(), key=lambda t: str(t[0])):
        pc = np.concatenate([t["planted_cells"] for t in v]); oc = np.concatenate([t["other_offdiag"] for t in v])
        log.append(f"(e1) planted cells {k}: gamma planted min {pc.min():.4f} median {np.median(pc):.4f}; other off-diag min {oc.min():.4f} median {np.median(oc):.4f}")
    # (e3, RL-513) real approach-2 fits against the fitted-truth no-link worlds: per relation, each fit's smallest
    # off-diagonal gamma; real median of these minima vs the distribution of the worlds' minima (count of worlds at or
    # below the real median; 5th percentile and median of the world minima).
    nl = [x for x in planted if x["world"]["truth"] == "fitted" and x["world"]["rho"] == 0]
    r2 = [x for x in real if x["approach"] == 2]
    if nl and r2:
        for r in sorted(r2[0]["gamma"]):
            if r not in nl[0]["gamma"]:
                continue
            rm = float(np.median([x["gamma"][r]["offdiag_min"] for x in r2]))
            wm = np.array([x["gamma"][r]["offdiag_min"] for x in nl])
            log.append(f"(e3) {r:<20} real approach 2 median fit minimum {rm:.4f}; no-link worlds ({len(wm)}) minimum q05 "
                       f"{np.percentile(wm, 5):.4f}, median {np.median(wm):.4f}, range {wm.min():.4f}-{wm.max():.4f}; "
                       f"worlds at or below the real median: {int((wm <= rm).sum())}/{len(wm)}")
    # (e2)
    ms = defaultdict(list)
    for x in real:
        for r, v in x["match_strength"].items():
            ms[(x["approach"], r)].append(v)
    for k, v in sorted(ms.items()):
        log.append(f"(e2) approach {k[0]} {k[1]:<20} match strength min {min(v):.5f} median {np.median(v):.5f}")
    json.dump({"real": real, "planted": planted}, open(out + ".json", "w"), default=float)
    open(out + ".log", "w").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
