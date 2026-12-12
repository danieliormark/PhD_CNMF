# RL-583: summary of stage-1 M1 (seed agreement) for the choice of world type (owner criterion: fits most like the real fits).
# Per approach, type, world: gap = mean over facet x tie-count band cells of (world overlap - real median overlap).
# Yardstick: the same cell-mean computed for each real seed pair (RL-566) minus the real median: its spread across real pairs.
import json, numpy as np
S = json.load(open("fit/results/degree_worlds/s1_readings_rl583.json"))["seed_agreement"]
Y = json.load(open("fit/results/stage2/yardstick_checks_rl566_seed.json"))
out = []
for ap in (2, 1):
    YY = [y for y in Y if y["approach"] == ap]
    cells = [(f, b) for f in YY[0]["p3"] for b in YY[0]["p3"][f]]
    real = {c: np.median([y["p3"][c[0]][c[1]]["overlap"] for y in YY]) for c in cells}
    rgap = [np.mean([y["p3"][f][b]["overlap"] - real[(f, b)] for f, b in cells]) for y in YY]
    out.append(f"approach {ap}: {len(cells)} cells; real seed pairs n {len(YY)}: cell-mean gap to real median q10 {np.quantile(rgap,.1):+.3f} q90 {np.quantile(rgap,.9):+.3f} (sd {np.std(rgap,ddof=1):.3f})")
    G = {}
    for t in ("W0", "W1", "W2"):
        g = {u["ws"]: np.mean([u["p3"][f][b]["overlap"] - real[(f, b)] for f, b in cells if b in u["p3"].get(f, {})])
             for u in S if u["approach"] == ap and u["type"] == t}
        G[t] = g; v = np.array(list(g.values()))
        out.append(f"  {t}: worlds {len(v)}  gap median {np.median(v):+.3f} [q10 {np.quantile(v,.1):+.3f}, q90 {np.quantile(v,.9):+.3f}]  |gap| median {np.median(abs(v)):.3f}")
    ws = sorted(set(G["W1"]) & set(G["W2"]))
    d = np.array([abs(G["W2"][w]) - abs(G["W1"][w]) for w in ws])
    out.append(f"  paired |gap W2| - |gap W1| over {len(ws)} worlds: median {np.median(d):+.3f}, W2 closer in {int((d<0).sum())}/{len(ws)}")
    for f in sorted({c[0] for c in cells}):
        row = []
        for t in ("W1", "W2"):
            v = [np.mean([u["p3"][f][b]["overlap"] - real[(f, b)] for b in u["p3"][f]]) for u in S if u["approach"] == ap and u["type"] == t and f in u["p3"]]
            row.append(f"{t} {np.median(v):+.3f}")
        out.append(f"    {f:12s} " + "  ".join(row))
open("fit/results/degree_worlds/s1_choice_summary_rl583.log", "w").write("\n".join(out) + "\n"); print("\n".join(out))

# ---- bootstrap over worlds (2,000 resamples): M1 paired difference and M2 difference W2 - W1 per relational matrix
from fit.degree_worlds_s1_readings import real_rows
D = json.load(open("fit/results/degree_worlds/s1_readings_rl583.json")); B = D["betas"]; rng = np.random.default_rng(583)
out2 = ["", "bootstrap over worlds (2,000 resamples, worlds drawn with replacement, both fits of a world kept together)"]
for ap in (2, 1):
    YY = [y for y in Y if y["approach"] == ap]; cells = [(f, b) for f in YY[0]["p3"] for b in YY[0]["p3"][f]]
    real = {c: np.median([y["p3"][c[0]][c[1]]["overlap"] for y in YY]) for c in cells}
    g = {t: {u["ws"]: np.mean([u["p3"][f][b]["overlap"] - real[(f, b)] for f, b in cells]) for u in S
             if u["approach"] == ap and u["type"] == t} for t in ("W1", "W2")}
    ws = np.array(sorted(g["W1"])); d = np.array([abs(g["W2"][w]) - abs(g["W1"][w]) for w in ws])
    bs = [np.median(d[rng.integers(0, len(d), len(d))]) for _ in range(2000)]
    out2.append(f"approach {ap} M1 median paired |gap W2|-|gap W1| {np.median(d):+.3f}, 90% interval [{np.quantile(bs,.05):+.3f}, {np.quantile(bs,.95):+.3f}]")
    rr = real_rows(ap)
    for r in sorted(rr[0]["seesaw"]):
        br = np.array([np.array(o["seesaw"][r]["beta"], float) for o in rr])
        bw = {t: {w: [np.array(v["seesaw"][r]["beta"], float) for k, v in B.items()
                      if k.split("|")[0] == str(ap) and k.split("|")[2] == t and int(k.split("|")[1]) == w]
                  for w in ws} for t in ("W1", "W2")}
        def m2(t, sel):
            X = np.array([x for w in sel for x in bw[t][w]]); dd = []
            for k in range(4):
                for l in range(k + 1, 4):
                    a, b = br[:, k, l], X[:, k, l]; a, b = a[np.isfinite(a)], b[np.isfinite(b)]
                    dd.append(abs(np.median(b) - np.median(a)))
            return np.mean(dd)
        obs = m2("W2", ws) - m2("W1", ws)
        bs = []
        for _ in range(2000):
            sel = ws[rng.integers(0, len(ws), len(ws))]; bs.append(m2("W2", sel) - m2("W1", sel))
        out2.append(f"   M2 {r:22s} W2 - W1 {obs:+.3f}  90% [{np.quantile(bs,.05):+.3f}, {np.quantile(bs,.95):+.3f}]")
open("fit/results/degree_worlds/s1_choice_summary_rl583.log", "a").write("\n".join(out2) + "\n"); print("\n".join(out2))
