# Copied from scratch for reproducibility (RL-564). Run: python -I fit/yardstick_checks_rl564_summary.py OUT.json fit/results/planted_offdiag/community_link_readings.json PLOT.png
# RL-564 scratch summary of p564_out.json (P1, P3). Usage: python -I p564_summary.py p564_out.json readings.json plot.png
import sys, json
import numpy as np
from collections import defaultdict
from scipy.stats import spearmanr, rankdata

D = json.load(open(sys.argv[1])); RD = json.load(open(sys.argv[2]))["per_fit"]; PNG = sys.argv[3]
units = D["units"]; nol = {u["ws"]: u for u in units if "p3" in u}
rng = np.random.default_rng(564)

# ---------------- P1: score vs truth co-membership, within comparison
comp = defaultdict(dict)                 # (r, r2, f, k, l) -> {ws: (s, c)}
for ws_s, lst in D["scores"].items():
    ws = int(ws_s)
    for r, r2, f, k, l, s, b1, b2 in lst:
        c = nol[ws]["source_comem"][f][f"{k}{l}"]
        comp[(r, r2, f, k, l)][ws] = (s, c)
keys = sorted(comp)
worlds = sorted(nol)
print("comparisons", len(keys), "worlds", len(worlds))
S = np.full((len(keys), len(worlds)), np.nan); C = np.full_like(S, np.nan)
for i, kk in enumerate(keys):
    for j, ws in enumerate(worlds):
        if ws in comp[kk]:
            S[i, j], C[i, j] = comp[kk][ws]


def rho_rows(S, C):
    out = []
    for i in range(len(S)):
        m = np.isfinite(S[i]) & np.isfinite(C[i])
        out.append(spearmanr(S[i, m], C[i, m])[0] if m.sum() >= 10 else np.nan)
    return np.array(out)


rho = rho_rows(S, C)
null_med = []
for _ in range(1000):
    perm = rng.permutation(len(worlds))
    null_med.append(np.nanmedian(rho_rows(S, C[:, perm])))
null_med = np.array(null_med)
print(f"P1 per-comparison Spearman: median {np.nanmedian(rho):.3f}, IQR [{np.nanpercentile(rho,25):.3f}, {np.nanpercentile(rho,75):.3f}], "
      f"share > 0 {np.nanmean(rho > 0):.2f}; permutation null of the median: q05 {np.quantile(null_med,.05):.3f}, "
      f"q50 {np.median(null_med):.3f}, q95 {np.quantile(null_med,.95):.3f}; p (null >= obs) {(1+np.sum(null_med >= np.nanmedian(rho)))/1001:.3f}")
facet_of = np.array([k[2] for k in keys])
for f in ("child", "article"):
    sel = facet_of == f
    nm = []
    for _ in range(1000):
        perm = rng.permutation(len(worlds)); nm.append(np.nanmedian(rho_rows(S[sel], C[sel][:, perm])))
    print(f"   shared facet {f}: {sel.sum()} comparisons, median rho {np.nanmedian(rho[sel]):.3f}, "
          f"null q05/q95 {np.quantile(nm,.05):.3f}/{np.quantile(nm,.95):.3f}")


def slope(S, C, cols):
    s = S[:, cols]; c = C[:, cols]
    s = s - np.nanmean(s, 1, keepdims=True); c = c - np.nanmean(c, 1, keepdims=True)
    m = np.isfinite(s) & np.isfinite(c)
    return float((s[m] * c[m]).sum() / (c[m] ** 2).sum())


slopes = {}
for f in ("child", "article", "all"):
    sel = np.ones(len(keys), bool) if f == "all" else facet_of == f
    b = slope(S[sel], C[sel], np.arange(len(worlds)))
    bs = [slope(S[sel], C[sel], rng.integers(0, len(worlds), len(worlds))) for _ in range(1000)]
    csd = np.nanmedian(np.nanstd(C[sel], 1))
    slopes[f] = (b, np.quantile(bs, .05), np.quantile(bs, .95))
    print(f"P1 within-comparison slope ({f}): {b:.3f} score per unit co-membership, boot90 [{np.quantile(bs,.05):.3f}, "
          f"{np.quantile(bs,.95):.3f}]; median within-comparison SD of co-membership {csd:.5f} "
          f"(range of truth co-membership over comparisons {np.nanmin(C[sel]):.4f}-{np.nanmax(C[sel]):.4f})")

# reference spread per comparison
spread = np.nanquantile(S, .95, axis=1) - np.nanmedian(S, 1)
print(f"reference spread (q95 - median over worlds), median over comparisons {np.nanmedian(spread):.3f} "
      f"[min {np.nanmin(spread):.3f}, max {np.nanmax(spread):.3f}]")

# ---------------- size of absorbed-link mixing: link-world fit vs no-link fit of the same world seed
print("\nAbsorbed-link mixing: co-membership at the planted pairs, link-world fit minus no-link fit (same world seed)")
from statistics import median
for link in ("child_article", "article_article"):
    for rho_ in (0.1, 0.3):
        for f in ("child", "article"):
            dl = []
            for u in units:
                if "p3" in u or u["link"] != link or u["rho"] != rho_:
                    continue
                if u["ws"] not in nol:
                    continue
                for kl in ("01", "23"):
                    dl.append(u["refit_comem"][f][kl] - nol[u["ws"]]["refit_comem"][f][kl])
            if not dl:
                continue
            dl = np.array(dl); b = slopes[f]
            base = np.median([nol[w]["refit_comem"][f][kl] for w in nol for kl in ("01", "23")])
            print(f"  {link} rho {rho_}, facet {f}: delta median {np.median(dl):.4f} [q10 {np.quantile(dl,.1):.4f}, q90 "
                  f"{np.quantile(dl,.9):.4f}] (no-link fit level {base:.4f}, n {len(dl)}); implied reference shift = slope x "
                  f"delta {b[0]*np.median(dl):+.4f} [boot90 {b[1]*np.median(dl):+.4f}, {b[2]*np.median(dl):+.4f}]")

# planted-pair scores in link worlds, for scale
from collections import defaultdict as dd
sys.path.insert(0, ".")
def ss(beta, pairs):
    out = []
    for r, r2, f in pairs:
        B1, B2 = np.array(beta[r], float), np.array(beta[r2], float)
        for k, l in ((0, 1), (2, 3)):
            if np.isfinite(B1[k, l]) and np.isfinite(B2[k, l]):
                out.append((r, r2, min(1 - B1[k, l], B2[k, l] - 1)))
    return out
pp = dd(list)
for r in RD:
    w = r["world"]
    if w["truth"] != "fitted" or w.get("lambda_child") is not None or w["rho"] not in (0.1, 0.3):
        continue
    if w["link_relation"] not in ("child_article", "article_article"):
        continue
    for r1, r2, s in ss({k: v["beta"] for k, v in r["seesaw"].items()}, r["shared_pairs"]):
        if r1 == w["link_relation"]:
            pp[(w["link_relation"], w["rho"], r2)].append(s)
print("\nPlanted-pair seesaw scores in link worlds (median over worlds x planted pairs), for scale:")
for k in sorted(pp):
    print(f"  {k}: median {np.median(pp[k]):.3f}, n {len(pp[k])}")

# ---------------- P3
print("\nP3: source real fit vs world refit, by real tie count; median [min, max] over 50 worlds")
facets = sorted(next(iter(nol.values()))["p3"])
for f in facets:
    for band in [b for b in next(iter(nol.values()))["p3"][f]]:
        vals = {m: np.array([nol[w]["p3"][f][band][m] for w in nol if band in nol[w]["p3"][f]])
                for m in ("n", "mixed_source", "mixed_refit", "same_main", "main_source", "main_refit")}
        g = lambda m: f"{np.median(vals[m]):.3f} [{vals[m].min():.3f}, {vals[m].max():.3f}]"
        print(f"  {f:13s} ties {band:9s} n {int(np.median(vals['n'])):6d}  mixed source {g('mixed_source')}  "
              f"refit {g('mixed_refit')}  same main {g('same_main')}")

# ---------------- plot
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for f, col in (("child", "tab:orange"), ("article", "tab:blue")):
    sel = facet_of == f
    s = S[sel] - np.nanmean(S[sel], 1, keepdims=True); c = C[sel] - np.nanmean(C[sel], 1, keepdims=True)
    ax[0].scatter(c.ravel(), s.ravel(), s=4, alpha=.35, color=col, label=f"shared facet: {f}")
ax[0].set_xlabel("truth co-membership on {k,l}, minus its mean over worlds (same comparison)")
ax[0].set_ylabel("world seesaw score, minus its mean over worlds")
ax[0].legend(); ax[0].set_title("P1: within-comparison relation (50 no-link worlds)")
ax[1].hist(rho[np.isfinite(rho)], bins=25, color="grey", alpha=.8, label="observed")
ax[1].axvline(np.quantile(null_med, .05), ls="--", color="k"); ax[1].axvline(np.quantile(null_med, .95), ls="--", color="k",
                                                                             label="null q05/q95 of the median")
ax[1].axvline(np.nanmedian(rho), color="red", label="observed median")
ax[1].set_xlabel("Spearman correlation per comparison"); ax[1].set_ylabel("comparisons"); ax[1].legend(fontsize=8)
ax[1].set_title("P1: correlation per comparison (84)")
fig.tight_layout(); fig.savefig(PNG, dpi=110)
print("plot", PNG)
