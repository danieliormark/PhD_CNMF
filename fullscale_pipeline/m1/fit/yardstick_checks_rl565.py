# RL-565 (owner: "In P3 ... you again used same main community. Haven't we previously discussed using measures more
# suitable for mixed membership ...?"). P3 redone with the soft measures of the GLOSSARY convention "Measures on membership
# distributions — preferred uses": same entity across two fits -> overlap sum_k min(p_k, q_k) (primary) and
# Jensen-Shannon distance in bits (beside), each against a chance level (source profile vs the refit profile of a random
# other entity of the same facet and tie-count band); concentration of one profile -> sum_k p_k^2 (co-membership of the
# profile with itself: chance that two draws from it fall in the same community; 1 pure, 1/K even). Main-community
# measures of RL-564 kept as secondary. Saved fits only.
# Run: cd fullscale_pipeline/m1 && python fit/yardstick_checks_rl565.py OUT.json
import os, sys, json
os.environ["M1_ALIGNED"] = "1"
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import Pool
from fit.yardstick_checks_rl564 import RD, BANDS, degrees, source_P, refit_P


def js_bits(P, Q):
    M = 0.5 * (P + Q)
    def kl(A, B):
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(A > 0, A * np.log2(A / np.maximum(B, 1e-300)), 0.0)
        return t.sum(1)
    return np.sqrt(np.maximum(0.5 * kl(P, M) + 0.5 * kl(Q, M), 0.0))


def unit(args):
    row, deg = args
    ws = row["world"]["world_seed"]; rng = np.random.default_rng(565 + ws)
    S, R = source_P(ws), refit_P(row)
    out = {"ws": ws, "p3": {}}
    for f in S:
        d = deg[f]; out["p3"][f] = {}
        for lo, hi in BANDS:
            idx = np.nonzero((d >= lo) & (d <= hi))[0]
            if len(idx) == 0:
                continue
            p, q = S[f][idx], R[f][idx]
            qc = q[rng.permutation(len(idx))]                      # chance: another entity's refit profile, same band
            ov, ovc = np.minimum(p, q).sum(1), np.minimum(p, qc).sum(1)
            js, jsc = js_bits(p, q), js_bits(p, qc)
            out["p3"][f][f"{lo}-{hi}"] = {
                "n": int(len(idx)), "overlap": float(ov.mean()), "overlap_chance": float(ovc.mean()),
                "overlap_q10": float(np.quantile(ov, .1)), "js": float(js.mean()), "js_chance": float(jsc.mean()),
                "conc_source": float((p ** 2).sum(1).mean()), "conc_refit": float((q ** 2).sum(1).mean()),
                "main_share_source": float(p.max(1).mean()), "main_share_refit": float(q.max(1).mean()),
                "same_main": float((p.argmax(1) == q.argmax(1)).mean())}
    return out


def main(out):
    rows = json.load(open(RD))["per_fit"]
    nolink = [r for r in rows if r["world"]["truth"] == "fitted" and r["world"].get("lambda_child") is None
              and r["world"]["rho"] == 0.0]
    deg = degrees()
    with Pool(12) as p:
        U = p.map(unit, [(r, deg) for r in nolink])
    json.dump(U, open(out, "w"))
    keys = ("n", "overlap", "overlap_chance", "overlap_q10", "js", "js_chance", "conc_source", "conc_refit",
            "main_share_source", "main_share_refit", "same_main")
    print("facet band | n | overlap [chance] (q10) | JS bits [chance] | concentration source -> refit | main share source "
          "-> refit | same main   (median over worlds; [min, max] for overlap)")
    for f in sorted(U[0]["p3"]):
        for b in U[0]["p3"][f]:
            v = {k: np.array([u["p3"][f][b][k] for u in U if b in u["p3"][f]]) for k in keys}
            m = {k: np.median(v[k]) for k in keys}
            print(f"{f:12s} {b:9s} | {int(m['n']):6d} | {m['overlap']:.3f} [{v['overlap'].min():.3f}, {v['overlap'].max():.3f}] "
                  f"chance {m['overlap_chance']:.3f} (q10 {m['overlap_q10']:.3f}) | {m['js']:.3f} chance {m['js_chance']:.3f} | "
                  f"{m['conc_source']:.3f} -> {m['conc_refit']:.3f} | {m['main_share_source']:.3f} -> {m['main_share_refit']:.3f} | "
                  f"{m['same_main']:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
