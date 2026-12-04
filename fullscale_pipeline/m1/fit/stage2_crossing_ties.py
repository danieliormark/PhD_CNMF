# Crossing ties between sharply placed entities at K 4 / K 6 (owner 2026-12-04: "Please run a and b", after RL-481's margin
# split and the owner's penalty question; RL-483). Saved fits only; aligned numbering; weighted memberships (squared size).
# (a) Held-out existence by tie class. Hidden cells (ties and sampled empty cells of the fit's hold-out group) are classed
#     by the memberships of their two ends (fitted on visible ties only): both ends sharp (margin = largest − second largest
#     membership >= 0.2) and in different main communities ("sharp, crossing"); both sharp, same main community ("sharp,
#     within"); at least one end with margin < 0.2 ("an end near a tie"). Soft classes beside: co-membership
#     C_ij = sum_k p_ik q_jk < 0.2 / 0.2-0.5 / >= 0.5. Per class: AUC of the class's hidden ties against ALL hidden empty
#     cells (is the tie ranked above a random empty cell? — the "missed tie" reading) and against the hidden empty cells
#     of the same class (ranking within the class), each for the model (reconstructed value) and for the degree-only rule
#     (visible tie count of the row entity x that of the column entity, as measures.heldout_two_part); gain = model − rule.
# (b) Residual tie weight between communities. Per relation, K x K matrices: data D[k,l] = sum over visible ties of
#     x_ij p_ik q_jl; reconstruction R[k,l] = the same over the cells the loss sees with xhat (stage2_closure.recon_kk);
#     each as a share of its own total. Pair rebuild ratio R_share / D_share; residual (D_share − R_share). Soft main,
#     hard (one-hot main communities) beside. Communities of every fit matched to a reference fit of the cell (group 0,
#     first seed) by Hungarian assignment on the cosine of article membership columns (the article set is the same in every
#     group), so pairs can be averaged; matched cosines reported. Label-free per fit: share of the data's between-community
#     weight in pairs rebuilt below 0.8, and the largest pair's share of the missing between-community weight.
# Summary: mean over seeds per group, mean +- SE over the 10 groups; seed SD (mean within-group SD).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_crossing_ties --out fit/results/stage2/crossing_ties.json --workers 10
import os
os.environ["M1_ALIGNED"] = "1"
import argparse, json, math
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from .stage2_readings import stage2_cells
from .stage2_closure import recon_kk, onehot, margin, BAND

CELLS = {1: (4, 6), 2: (4, 6)}
HELDOUT_ONLY = os.environ.get("M1_HELDOUT_ONLY") == "1"   # (a) only (re-run 2026-12-04 with AP, RL-484)
SOFT_BINS = ((0.0, 0.2), (0.2, 0.5), (0.5, 1.01))
from .measures import _auc, within_class_ap


def classes(Pa, Pb, r, c):
    ma, mb = margin(Pa)[r] >= BAND, margin(Pb)[c] >= BAND
    same = Pa[r].argmax(1) == Pb[c].argmax(1)
    hard = {"sharp_crossing": ma & mb & ~same, "sharp_within": ma & mb & same, "an_end_near_tie": ~(ma & mb)}
    C = (Pa[r] * Pb[c]).sum(1)
    soft = {f"comembership_{lo}_{min(hi, 1.0)}": (C >= lo) & (C < hi) for lo, hi in SOFT_BINS}
    return {**hard, **soft}


def _ap_block(ht, he, wt, we, dt, de, rd, scale, kt, ke):
    """AP within tie-count classes (the decided existence measure, measures.within_class_ap) of the hidden ties in kt
    against the hidden empty cells in ke: model, degree-only reference (tie weights), degree-only rule (tie counts),
    chance; gains = model minus each."""
    if kt.sum() == 0 or ke.sum() == 0:
        return {}
    am, left, ch = within_class_ap(ht, he, rd, scale, kt, ke)
    aw = within_class_ap(wt, we, rd, scale, kt, ke)[0]; ac = within_class_ap(dt, de, rd, scale, kt, ke)[0]
    if am is None:
        return {}
    return {"model": am, "ref_weights": aw, "rule_counts": ac, "chance": ch, "left_out": left,
            "gain_vs_ref_weights": am - aw, "gain_vs_rule_counts": am - ac}


def heldout_by_class(U, Z, rd, Pa, Pb):
    if len(rd.hid_tie_row) == 0:
        return None
    A, B, Zr = U[rd.row_facet], U[rd.col_facet], Z[rd.name]
    tr, tc, er, ec = rd.hid_tie_row, rd.hid_tie_col, rd.hid_empty_row, rd.hid_empty_col
    ht = ((A[tr] @ Zr) * B[tc]).sum(1); he = ((A[er] @ Zr) * B[ec]).sum(1)
    nr = np.bincount(rd.tie_row, minlength=rd.shape[0]); nc = np.bincount(rd.tie_col, minlength=rd.shape[1])
    dt = nr[tr].astype(float) * nc[tc]; de = nr[er].astype(float) * nc[ec]
    ct, ce = classes(Pa, Pb, tr, tc), classes(Pa, Pb, er, ec)
    # degree-only reference (tie weights): summed visible tie values of the row entity x those of the column entity (ranks
    # cells as x^0 = row total x column total / grand total; the reference of every held-out gain in the project)
    sr = np.bincount(rd.tie_row, weights=rd.tie_val, minlength=rd.shape[0]); sc = np.bincount(rd.tie_col, weights=rd.tie_val, minlength=rd.shape[1])
    wt, we = sr[tr] * sc[tc], sr[er] * sc[ec]
    n_empty_obs = int(rd.obs_row_mask.sum()) * rd.shape[1] - (rd.shape[0] if rd.diag_masked else 0) - len(rd.tie_row) - len(tr)
    scale = math.floor(0.10 * n_empty_obs) / len(he)          # each sampled empty cell stands for `scale` empty cells
    allE = np.ones(len(he), bool)
    out = {"all": {"auc_model": _auc(ht, he), "auc_degree": _auc(dt, de)}}
    for lab, kt, ke in (("all", np.ones(len(ht), bool), allE),):
        out["all"].update(_ap_block(ht, he, wt, we, dt, de, rd, scale, kt, ke))
    for k in ct:
        m, me = ct[k], ce[k]
        x = {"tie_share": float(m.mean()), "tie_weight_share": float(rd.hid_tie_val[m].sum() / rd.hid_tie_val.sum()),
             "empty_share": float(me.mean())}
        if m.sum() >= 5:
            x.update({f"ap_vs_all_empty_{k2}": v2 for k2, v2 in _ap_block(ht, he, wt, we, dt, de, rd, scale, m, allE).items()})
            x.update({f"ap_within_class_{k2}": v2 for k2, v2 in _ap_block(ht, he, wt, we, dt, de, rd, scale, m, me).items()})
            x["vs_all_empty_model"] = _auc(ht[m], he); x["vs_all_empty_degree"] = _auc(dt[m], de)
            x["vs_all_empty_gain"] = x["vs_all_empty_model"] - x["vs_all_empty_degree"]
            if me.sum() >= 20:
                x["within_class_model"] = _auc(ht[m], he[me]); x["within_class_degree"] = _auc(dt[m], de[me])
                x["within_class_gain"] = x["within_class_model"] - x["within_class_degree"]
        out[k] = x
    return out


def pair_matrices(U, Z, rd, Pa, Pb):
    r, c, v = rd.tie_row, rd.tie_col, rd.tie_val
    out = {}
    for form, (Wa, Wb) in (("soft", (Pa, Pb)), ("hard", (onehot(Pa), onehot(Pb)))):
        D = (Wa[r] * v[:, None]).T @ Wb[c]
        R = recon_kk(U, Z, rd, Wa, Wb)
        out[form] = {"D": D / D.sum(), "R": R / R.sum()}
    return out


def label_free(D, R):
    off = ~np.eye(len(D), dtype=bool)
    ratio = np.where(D > 0, R / np.maximum(D, 1e-300), np.nan)
    low = off & (ratio < 0.8)
    miss = np.clip(D - R, 0, None) * off
    return {"between_data": float(D[off].sum()), "between_recon": float(R[off].sum()),
            "between_data_share_in_pairs_below_0.8": float(D[low].sum() / D[off].sum()) if D[off].sum() > 0 else None,
            "largest_pair_share_of_missing": float(miss.max() / miss.sum()) if miss.sum() > 0 else None,
            "pair_ratio_min": float(np.nanmin(ratio[off])), "pair_ratio_max": float(np.nanmax(ratio[off]))}


def unit(task):
    a, K, r_, g, dirs = task
    from .aggregate import load_fit, _rds_of, load_UZ
    from . import measures as M
    fits = sorted([f for f in (load_fit(d) for d in dirs) if f["result"]["converged"]], key=lambda f: f["job"]["seed"])
    rds = {rd.name: rd for rd in _rds_of(fits[0]["job"])}
    rows = []
    for f in fits:
        U, Z = load_UZ(f["dir"])
        P = {x: d["P"] for x, d in M.weighted_memberships(U, Z, {x: tuple(v) for x, v in f["result"]["relations"].items()}).items()}
        row = {"seed": f["job"]["seed"], "P_article": P["article"].astype(np.float32), "heldout": {}, "pairs": {}}
        for name, rd in rds.items():
            Pa, Pb = P[rd.row_facet], P[rd.col_facet]
            h = heldout_by_class(U, Z, rd, Pa, Pb)
            if h is not None:
                row["heldout"][name] = h
            if not HELDOUT_ONLY:
                row["pairs"][name] = pair_matrices(U, Z, rd, Pa, Pb)
        rows.append(row)
    return {"approach": a, "K": K, "group": g, "rows": rows}


def _ms(x):
    x = np.array([v for v in x if v is not None and not (isinstance(v, float) and math.isnan(v))], float)
    if not len(x):
        return None
    return {"mean": float(x.mean()), "se": float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else None, "groups": len(x)}


def flat(x, pre=""):
    out = {}
    for k, v in x.items():
        if isinstance(v, dict):
            out.update(flat(v, f"{pre}{k}|"))
        elif v is not None:
            out[pre + k] = float(v)
    return out


def summarise(units):
    S = {}
    for (a, K) in sorted({(u["approach"], u["K"]) for u in units}):
        us = sorted([u for u in units if u["approach"] == a and u["K"] == K], key=lambda u: u["group"])
        ref = us[0]["rows"][0]["P_article"]
        Aref = ref / np.maximum(np.linalg.norm(ref, axis=0), 1e-300)
        cell = {"heldout": {}, "pairs": {}, "label_free": {}, "match_cosine": None}
        # (a)
        gm, sd = [], []
        for u in us:
            fl = [flat(rw["heldout"]) for rw in u["rows"]]
            keys = set().union(*fl)
            gm.append({k: float(np.mean([f[k] for f in fl if k in f])) for k in keys})
            sd.append({k: float(np.std([f[k] for f in fl if k in f], ddof=1)) for k in keys if sum(k in f for f in fl) > 1})
        keys = sorted(set().union(*gm))
        cell["heldout"] = {k: {**(_ms([g.get(k) for g in gm]) or {}), "seed_sd": float(np.mean([s[k] for s in sd if k in s])) if any(k in s for s in sd) else None}
                           for k in keys}
        if HELDOUT_ONLY:
            S[f"approach_{a}_K{K}"] = cell; continue
        # (b) matched pair matrices
        cos_all = []
        per_group = {}
        lf_g = []
        for u in us:
            mats, lfs = {}, []
            for rw in u["rows"]:
                P = rw["P_article"]; Bm = P / np.maximum(np.linalg.norm(P, axis=0), 1e-300)
                cs = Aref.T @ Bm
                ri, ci = linear_sum_assignment(-cs); perm = ci[np.argsort(ri)]   # reference k <- fit's perm[k]
                cos_all.append(float(cs[np.arange(K), perm].mean()))
                lf = {}
                for name, d in rw["pairs"].items():
                    for form, m in d.items():
                        Dm, Rm = m["D"][np.ix_(perm, perm)], m["R"][np.ix_(perm, perm)]
                        mats.setdefault((name, form), []).append((Dm, Rm))
                        lf[f"{name}|{form}"] = label_free(m["D"], m["R"])
                lfs.append(flat(lf))
            for key, lst in mats.items():
                per_group.setdefault(key, []).append((np.mean([x[0] for x in lst], 0), np.mean([x[1] for x in lst], 0)))
            ks = set().union(*lfs)
            lf_g.append({k: float(np.mean([f[k] for f in lfs if k in f])) for k in ks})
        cell["match_cosine"] = {"mean": float(np.mean(cos_all)), "min": float(np.min(cos_all))}
        for (name, form), lst in per_group.items():
            Dg = np.array([x[0] for x in lst]); Rg = np.array([x[1] for x in lst])
            ratio = Rg / np.maximum(Dg, 1e-300)
            cell["pairs"][f"{name}|{form}"] = {
                "data_share_mean": Dg.mean(0).tolist(), "recon_share_mean": Rg.mean(0).tolist(),
                "ratio_mean": ratio.mean(0).tolist(), "ratio_se": (ratio.std(0, ddof=1) / math.sqrt(len(lst))).tolist(),
                "residual_mean": (Dg - Rg).mean(0).tolist(), "residual_se": ((Dg - Rg).std(0, ddof=1) / math.sqrt(len(lst))).tolist()}
        ks = sorted(set().union(*lf_g))
        cell["label_free"] = {k: _ms([g.get(k) for g in lf_g]) for k in ks}
        S[f"approach_{a}_K{K}"] = cell
    return S


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--only", help="a:K:group, for a test")
    a = ap.parse_args()
    ts = stage2_cells(CELLS)
    if a.only:
        x, K, g = map(int, a.only.split(":")); ts = [t for t in ts if (t[0], t[1], t[3]) == (x, K, g)]
    print(len(ts), "tasks", flush=True)
    with Pool(a.workers) as p:
        units = []
        for u in p.imap_unordered(unit, ts):
            units.append(u); print(f"  approach {u['approach']} K {u['K']} group {u['group']} ({len(units)}/{len(ts)})", flush=True)
    units.sort(key=lambda u: (u["approach"], u["K"], u["group"]))
    S = summarise(units)
    for u in units:                                      # drop the membership arrays and matrices from the per-group record
        for rw in u["rows"]:
            rw.pop("P_article"); rw.pop("pairs", None)
    json.dump({"summary": S, "per_group": units}, open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
