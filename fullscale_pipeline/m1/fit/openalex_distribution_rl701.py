"""RL-701: OpenAlex post-hoc context, step 2 — distribution view of primary topics across the four communities, core articles with a certain
main topic (OpenAlex primary-topic score >= 0.5). Owner 2026-12-18: "yes, run step 2 on the certain group". Plan: RL-695 C step 2 (profile table,
pattern classes, correspondence analysis); measures from RL-700.
Core of community k: membership share >= theta AND same main community in >= 80 % of the other 94 dominant-mode fits; theta 0.5 main, 0.75 / 0.9
as persistence. Topics: the 31 tested in RL-700 (primary topic of >= 10 of the 1,871 certain articles).
(a) Profile table: O_kt = core_k articles whose primary topic is t; chance-expected count E_kt = n_k * n_t / n (n_k core size, n_t the topic's
    count in the pooled cores, n pooled core size, all core articles incl. other topics); ratio O/E with a 95 % bootstrap interval (within cores).
(b) Pattern per topic: sign per community of the RL-700 step-1 result (BH q 0.05); comparing a core with the pooled average is d rescaled by
    (n - n_k) / n, so the test is the same.
(c) Correspondence analysis of the 4 x 31 count table (articles whose primary topic is outside the 31 left out): SVD of the standardised
    residuals; symmetric map in principal coordinates; inertia per dimension; topic contributions and quality (cos^2) in the first two dimensions.
    Overall association: Cramér's V with a null from 1,000 shuffles of community labels (RL-694 measure 4).
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_distribution_rl701.py
  -> RDS _analysis/openalex_rl701/distribution_rl701.{json,md}; figures fit/results/stage0/provisional_plots/openalex_rl701_*.png (not committed)"""
import os, json, glob, math
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl701/"; os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; GATE = 0.8; THETAS = (0.5, 0.75, 0.9); NBOOT = 2000; NPERM = 1000
rng = np.random.default_rng(701); COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

d0 = [d for d in glob.glob(ROOT + "/*/") if os.path.exists(d + "spec.json")
      and (lambda j: j["approach"] == 1 and j["seed"] == SEED and not (j.get("arm") or {}).get("swap"))(json.load(open(d + "spec.json"))["job"])]
assert len(d0) == 1; f = load_fit(d0[0]); assert f["result"]["converged"]; U, Z = load_UZ(d0[0])
P = M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})["article"]["P"]
H = np.load(RA + "openalex_rl694/stability.npz")["article"]
I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
prim = np.array([TOP[w]["primary"]["name"] for w in art_w]); certain = np.array([TOP[w]["primary"]["score"] >= 0.5 for w in art_w])
S700 = json.load(open(RA + "openalex_rl700/scan_rl700.json"))["schemes"]["certain | topics (primary)"]["rows"]
topics = sorted({r["label"] for r in S700}); assert len(topics) == 31
assert all(sum(certain & (prim == t)) >= 10 for t in topics)
step1 = {(r["community"], r["label"]): r for r in S700}

def core_table(theta):
    g = [np.where((P[:, k] >= theta) & (H >= GATE) & certain)[0] for k in range(K)]
    T = np.array([[np.sum(prim[x] == t) for t in topics] for x in g], float)
    return g, T
def ca(T):
    Pm = T / T.sum(); r = Pm.sum(1); c = Pm.sum(0)
    S = (Pm - np.outer(r, c)) / np.sqrt(np.outer(r, c)); u, s, vt = np.linalg.svd(S, full_matrices=False)
    F = u * s / np.sqrt(r)[:, None]; G = vt.T * s / np.sqrt(c)[:, None]; inert = s ** 2
    ctr = c[:, None] * G ** 2 / np.where(inert > 0, inert, 1)[None]; d2 = (G ** 2).sum(1); cos2 = G ** 2 / np.where(d2 > 0, d2, 1)[:, None]
    return dict(F=F, G=G, inertia=inert, total=float(inert.sum()), ctr=ctr, cos2=cos2, r=r, c=c)
def cramer(T):
    E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum(); chi = ((T - E) ** 2 / E).sum()
    return math.sqrt(chi / (T.sum() * (min(T.shape) - 1)))

R = {"topics": topics}
g, T = core_table(0.5); nk = np.array([len(x) for x in g]); n = nk.sum()
nt = np.array([sum(np.sum(prim[x] == t) for x in g) for t in topics])
E = np.outer(nk, nt) / n; ratio = T / E
idx = np.concatenate(g); lab = np.concatenate([[k] * len(x) for k, x in enumerate(g)]); Y = (prim[idx][:, None] == np.array(topics)[None]).astype(float)
pos = np.cumsum([0] + list(nk)); bs = []
for _ in range(NBOOT):
    b = np.concatenate([rng.integers(pos[k], pos[k + 1], nk[k]) for k in range(K)]); Yb = Y[b]
    Ob = np.stack([Yb[lab == k].sum(0) for k in range(K)]); ntb = Yb.sum(0); bs.append(Ob / np.where(ntb > 0, np.outer(nk, ntb) / n, np.nan))
bs = np.array(bs); rlo, rhi = np.nanpercentile(bs, 2.5, 0), np.nanpercentile(bs, 97.5, 0)
A = ca(T); obsV = cramer(T)
null = []
for _ in range(NPERM):
    pl = rng.permutation(lab); Tn = np.stack([Y[pl == k].sum(0) for k in range(K)]); null.append(cramer(Tn))
null = np.array(null)
sign = lambda k, t: ("+" if step1[(k, t)]["0.5"]["d"] > 0 else "−") if step1[(k, t)]["flagged"] else "·"
R["main"] = dict(core_sizes=nk.tolist(), n_in_topics=int(T.sum()), n_pooled=int(n), counts=T.tolist(), expected=E.tolist(), ratio=ratio.tolist(),
                 ratio_lo=rlo.tolist(), ratio_hi=rhi.tolist(), pattern={t: "".join(sign(k, t) for k in range(K)) for t in topics},
                 cramer_V=obsV, V_null_mean=float(null.mean()), V_null_95=float(np.percentile(null, 95)), V_p=float((1 + (null >= obsV).sum()) / (NPERM + 1)),
                 ca=dict(total_inertia=A["total"], inertia=A["inertia"].tolist(), share=(A["inertia"] / A["total"]).tolist(),
                         rows=A["F"][:, :3].tolist(), cols=A["G"][:, :3].tolist(), ctr=A["ctr"][:, :3].tolist(),
                         quality2=(A["cos2"][:, :2].sum(1)).tolist()))
R["persistence"] = {}
for th in THETAS[1:]:
    _, Tt = core_table(th); At = ca(Tt)
    # sign-align dimensions to the main solution through the community coordinates
    sg = np.sign((At["F"][:, :3] * A["F"][:, :3]).sum(0)); sg[sg == 0] = 1
    Gm, Gt = A["G"][:, :2], At["G"][:, :2] * sg[:2]
    R["persistence"][str(th)] = dict(core_sizes=Tt.sum(1).tolist(), cramer_V=cramer(Tt), share=(At["inertia"] / At["total"]).tolist(),
                                     corr_topic_coord_dim1=float(np.corrcoef(Gm[:, 0], Gt[:, 0])[0, 1]),
                                     corr_topic_coord_dim2=float(np.corrcoef(Gm[:, 1], Gt[:, 1])[0, 1]))
json.dump(R, open(O + "distribution_rl701.json", "w"), indent=0)

# ---- figures
order = np.argsort(A["G"][:, 0])
cmap = LinearSegmentedColormap.from_list("dv", ["#2166AC", "#F2F2F2", "#B2182B"])
lr = np.log2(np.clip(ratio, 1 / 16, 16))
fig, ax = plt.subplots(figsize=(7.2, 11))
im = ax.imshow(lr[:, order].T, cmap=cmap, vmin=-3, vmax=3, aspect="auto")
for yi, j in enumerate(order):
    for k in range(K):
        fl = step1[(k, topics[j])]["flagged"]
        ax.text(k, yi, f"{100 * T[k, j] / nk[k]:.1f}", ha="center", va="center", fontsize=7.5,
                color="white" if abs(lr[k, j]) > 1.9 else "#1a1a1a", fontweight="bold" if fl else "normal")
        if fl: ax.add_patch(plt.Rectangle((k - .5, yi - .5), 1, 1, fill=False, ec="#1a1a1a", lw=1.2))
ax.set_xticks(range(K)); ax.set_xticklabels([f"c{k}\n(n {nk[k]})" for k in range(K)])
ax.set_yticks(range(len(order))); ax.set_yticklabels([f"{topics[j]} ({nt[j]})" for j in order], fontsize=8)
for lbl, j in zip(ax.get_yticklabels(), order): lbl.set_color("#1a1a1a" if nt[j] >= 10 else "#9a9a9a")
cb = fig.colorbar(im, ax=ax, fraction=.04, pad=.02, ticks=[-3, -2, -1, 0, 1, 2, 3])
cb.ax.set_yticklabels(["1/8", "1/4", "1/2", "1", "2", "4", "8"]); cb.set_label("observed ÷ chance-expected count")
ax.set_title("Primary topics of core articles with a certain main topic\ncell: % of the community's core; box: flagged in step 1;\ngrey label: < 10 articles in the cores (n in brackets)", fontsize=9.5, loc="right")
for s in ax.spines.values(): s.set_visible(False)
plt.tight_layout(); plt.savefig(FIG + "openalex_rl701_profile_heatmap.png", dpi=140); plt.close()

from adjustText import adjust_text
fig, ax = plt.subplots(figsize=(10, 8)); sh = A["inertia"] / A["total"]
Gp = A["G"][:, :2]; Fp = A["F"][:, :2]
ax.axhline(0, color="#bbbbbb", lw=.8); ax.axvline(0, color="#bbbbbb", lw=.8)
ax.scatter(Gp[:, 0], Gp[:, 1], s=12 + 1.2 * nt, color="#8c8c8c", alpha=.75, edgecolor="white", lw=1)
texts = [ax.text(Gp[j, 0], Gp[j, 1], topics[j], fontsize=7.5, color="#333333" if nt[j] >= 10 else "#9a9a9a") for j in range(len(topics))]
for k in range(K):
    ax.scatter(Fp[k, 0], Fp[k, 1], s=220, color=COL[k], edgecolor="white", lw=2, zorder=3, marker="s")
    texts.append(ax.text(Fp[k, 0], Fp[k, 1], f"  c{k}", fontsize=12, fontweight="bold", color="#1a1a1a", zorder=4))
adjust_text(texts, x=np.r_[Gp[:, 0], Fp[:, 0]], y=np.r_[Gp[:, 1], Fp[:, 1]], ax=ax, expand=(1.2, 1.5), arrowprops=dict(arrowstyle="-", color="#999999", lw=.5))
ax.set_xlabel(f"dimension 1 ({100 * sh[0]:.0f} % of inertia)"); ax.set_ylabel(f"dimension 2 ({100 * sh[1]:.0f} % of inertia)")
ax.set_title("Correspondence analysis, core articles with a certain main topic: communities (squares) and primary topics\n(dots sized by articles in the cores; grey label: < 10 articles)", fontsize=10)
for s in ("top", "right"): ax.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig(FIG + "openalex_rl701_ca_map.png", dpi=140); plt.close()

# ---- report
m = R["main"]; L = ["# OpenAlex primary topics across communities, core articles with a certain main topic (RL-701, step 2)", "",
     f"Core sizes c0–c3: {nk.tolist()} (pooled {n}); articles whose primary topic is one of the 31 topics: {int(T.sum())}.",
     f"Cramér's V {obsV:.3f} (shuffle null mean {null.mean():.3f}, 95th {np.percentile(null, 95):.3f}, p {m['V_p']:.4f}).",
     f"CA total inertia {A['total']:.3f}; share by dimension: " + ", ".join(f"{100 * x:.1f} %" for x in sh[:3]), "",
     "| Topic | n in cores | pattern c0 c1 c2 c3 | ratio c0 | ratio c1 | ratio c2 | ratio c3 | dim 1 | dim 2 | ctr 1 % | ctr 2 % | quality 2D |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for j in order:
    t = topics[j]
    L.append(f"| {t} | {nt[j]} | {m['pattern'][t]} | " + " | ".join(f"{ratio[k, j]:.2f} [{rlo[k, j]:.2f}, {rhi[k, j]:.2f}]" for k in range(K))
             + f" | {A['G'][j, 0]:+.2f} | {A['G'][j, 1]:+.2f} | {100 * A['ctr'][j, 0]:.1f} | {100 * A['ctr'][j, 1]:.1f} | {A['cos2'][j, :2].sum():.2f} |")
L += ["", "Communities, principal coordinates (dim 1, dim 2, dim 3): " + "; ".join(f"c{k} ({A['F'][k, 0]:+.2f}, {A['F'][k, 1]:+.2f}, {A['F'][k, 2]:+.2f})" for k in range(K)), "",
      "Persistence: " + "; ".join(f"θ {th}: V {v['cramer_V']:.3f}, shares " + ", ".join(f"{100 * x:.1f} %" for x in v["share"][:3])
                                   + f", topic coordinates r dim 1 {v['corr_topic_coord_dim1']:.3f}, dim 2 {v['corr_topic_coord_dim2']:.3f}" for th, v in R["persistence"].items())]
open(O + "distribution_rl701.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
