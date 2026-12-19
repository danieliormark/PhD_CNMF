"""RL-705 (part 2): OpenAlex post-hoc context, step 2 redone as non-symmetric correspondence analysis (NSCA). Owner decisions RL-703/704 and
2026-12-19: "I agree to make the map community → topic, with tau reported in both directions against their shuffle nulls".
Articles: stable main community articles (highest membership share >= theta and stability >= 0.8; RL-697/704) with a certain main topic
(OpenAlex primary-topic score >= 0.5); theta 0.5 main, 0.75 / 0.9 persistence. Topics: every primary topic of these articles at theta 0.5
(no cut; 87 topics). Table T: rows = 4 communities (predictor), columns = topics (response), cell = articles.
NSCA (Lauro & D'Ambra 1984; Kroonenberg & Lombardo 1999): pi_kt = T_kt / n_k - c_t (share of community k's articles on topic t minus the
share in all communities = step 1's d times (n - n_k) / n); SVD of diag(sqrt r) Pi; Goodman-Kruskal tau(topic | community) =
sum_k r_k sum_t pi_kt^2 / (1 - sum_t c_t^2). Communities in principal coordinates F = diag(r^-1/2) U S, topics in standard coordinates V
(F V' = Pi, biplot: projection of a community on a topic's direction gives pi). Topic contribution to dim d = V_td^2.
Reverse direction reported too: tau(community | topic). Yardsticks: 1,000 shuffles of community labels among the pooled articles (sizes
kept) for both taus and for each dimension's tau (d-th largest); Light & Margolin (1971) chi-square C = (n-1)(I-1) tau (asymptotic, sparse).
Cells: difference in percentage points and ratio observed / chance-expected, 95 % bootstrap intervals (2,000 resamples within communities).
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_nsca_rl705.py
  -> RDS _analysis/openalex_rl705/nsca_rl705.{json,md}; figures fit/results/stage0/provisional_plots/openalex_rl705_{nsca_map,heatmap}.png"""
import os, json, glob
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import chi2
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl705/"; os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; GATE = 0.8; THETAS = (0.5, 0.75, 0.9); NBOOT = 2000; NPERM = 1000
rng = np.random.default_rng(7052); COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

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
step1 = {(r["community"], r["label"]): r for r in S700}

groups = lambda th: [np.where((P[:, k] >= th) & (H >= GATE) & certain)[0] for k in range(K)]
g = groups(0.5); topics = sorted(set(prim[np.concatenate(g)])); TI = {t: j for j, t in enumerate(topics)}; J = len(topics)
def table(gr):
    T = np.zeros((K, J))
    for k, x in enumerate(gr):
        for t in prim[x]:
            if t in TI: T[k, TI[t]] += 1
    return T
def taus(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; nk = T.sum(1); nt = T.sum(0)
    Pi = T / nk[:, None] - c
    t_tc = (r[:, None] * Pi ** 2).sum() / (1 - (c ** 2).sum())
    m = nt > 0; Q = T[:, m] / nt[m] - r[:, None]
    t_ct = (c[m] * (Q ** 2).sum(0)).sum() / (1 - (r ** 2).sum())
    return t_tc, t_ct
def nsca(T):
    n = T.sum(); r = T.sum(1) / n; c = T.sum(0) / n; Pi = T / T.sum(1)[:, None] - c
    u, s, vt = np.linalg.svd(np.sqrt(r)[:, None] * Pi, full_matrices=False)
    den = 1 - (c ** 2).sum()
    return dict(F=u * s / np.sqrt(r)[:, None], V=vt.T, s2=s ** 2, tau_dim=s ** 2 / den, tau=(s ** 2).sum() / den, Pi=Pi, r=r, c=c, uctr=u ** 2)

T = table(g); nk = T.sum(1).astype(int); n = int(T.sum()); nt = T.sum(0).astype(int); A = nsca(T)
assert np.allclose(A["F"] @ A["V"].T, A["Pi"]); t_tc, t_ct = taus(T); assert np.isclose(t_tc, A["tau"])
print("articles", n, "per community", nk.tolist(), "topics", J, "tau(topic|community)", round(t_tc, 4), "tau(community|topic)", round(t_ct, 4))
# shuffle null
idx = np.concatenate(g); lab = np.concatenate([[k] * len(x) for k, x in enumerate(g)]); col = np.array([TI[t] for t in prim[idx]])
def tab_from(l): Tn = np.zeros((K, J)); np.add.at(Tn, (l, col), 1); return Tn
nul = []
for _ in range(NPERM):
    Tn = tab_from(rng.permutation(lab)); a, b = taus(Tn); nul.append([a, b] + list(nsca(Tn)["tau_dim"][:3]))
nul = np.array(nul)
pv = lambda obs, col_: float((1 + (nul[:, col_] >= obs).sum()) / (NPERM + 1))
# Light & Margolin
LM = lambda tau, Ires, Jpred: (float((n - 1) * (Ires - 1) * tau), int((Ires - 1) * (Jpred - 1)))
C1, df1 = LM(t_tc, J, K); C2, df2 = LM(t_ct, K, J)
# bootstrap cells
pos = np.cumsum([0] + list(nk)); bd, br = [], []
for _ in range(NBOOT):
    b = np.concatenate([rng.integers(pos[k], pos[k + 1], nk[k]) for k in range(K)])
    Tb = np.zeros((K, J)); np.add.at(Tb, (lab[b], col[b]), 1)
    cb = Tb.sum(0) / n; bd.append(100 * (Tb / nk[:, None] - cb)); Eb = np.outer(nk, Tb.sum(0)) / n
    br.append(np.where(Eb > 0, Tb / np.where(Eb > 0, Eb, 1), np.nan))
bd, br = np.array(bd), np.array(br)
diff = 100 * A["Pi"]; E = np.outer(nk, nt) / n; ratio = T / E
dlo, dhi = np.percentile(bd, 2.5, 0), np.percentile(bd, 97.5, 0); rlo, rhi = np.nanpercentile(br, 2.5, 0), np.nanpercentile(br, 97.5, 0)
def pattern(t):
    if (0, t) not in step1: return "not tested"
    return "".join(("+" if step1[(k, t)]["0.5"]["d"] > 0 else "−") if step1[(k, t)]["flagged"] else "·" for k in range(K))
R = dict(topics=topics, main=dict(n=n, per_community=nk.tolist(), topic_n=nt.tolist(), counts=T.tolist(),
         tau_topic_given_community=float(t_tc), tau_tc_null_mean=float(nul[:, 0].mean()), tau_tc_null_95=float(np.percentile(nul[:, 0], 95)), tau_tc_p=pv(t_tc, 0),
         tau_community_given_topic=float(t_ct), tau_ct_null_mean=float(nul[:, 1].mean()), tau_ct_null_95=float(np.percentile(nul[:, 1], 95)), tau_ct_p=pv(t_ct, 1),
         chance_tau_formula=dict(topic_given_community=(K - 1) / (n - 1), community_given_topic=(J - 1) / (n - 1)),
         light_margolin=dict(topic_given_community=[C1, df1, float(chi2.sf(C1, df1))], community_given_topic=[C2, df2, float(chi2.sf(C2, df2))]),
         tau_dim=A["tau_dim"][:3].tolist(), dim_share=(A["s2"][:3] / A["s2"].sum()).tolist(),
         tau_dim_null_mean=nul[:, 2:].mean(0).tolist(), tau_dim_null_95=np.percentile(nul[:, 2:], 95, 0).tolist(),
         tau_dim_p=[pv(A["tau_dim"][d], 2 + d) for d in range(3)],
         F=A["F"][:, :3].tolist(), V=A["V"][:, :3].tolist(), community_ctr=A["uctr"][:, :3].tolist(),
         diff_pp=diff.tolist(), diff_lo=dlo.tolist(), diff_hi=dhi.tolist(), ratio=ratio.tolist(), ratio_lo=rlo.tolist(), ratio_hi=rhi.tolist(),
         pattern={t: pattern(t) for t in topics}))
R["persistence"] = {}
for th in THETAS[1:]:
    Tt = table(groups(th)); At = nsca(Tt); a, b = taus(Tt)
    sg = np.sign((At["F"][:, :3] * A["F"][:, :3]).sum(0)); sg[sg == 0] = 1
    Vt = At["V"][:, :3] * sg
    R["persistence"][str(th)] = dict(per_community=Tt.sum(1).astype(int).tolist(), n=int(Tt.sum()), topics_present=int((Tt.sum(0) > 0).sum()),
        tau_topic_given_community=float(a), tau_community_given_topic=float(b), dim_share=(At["s2"][:3] / At["s2"].sum()).tolist(),
        corr_topic_coord=[float(np.corrcoef(A["V"][:, d], Vt[:, d])[0, 1]) for d in range(3)],
        corr_community_coord=[float(np.corrcoef(A["F"][:, d], At["F"][:, d] * sg[d])[0, 1]) for d in range(3)])
json.dump(R, open(O + "nsca_rl705.json", "w"), indent=0)

# ---- figures: biplot (communities principal, topics standard coordinates as arrows, rescaled for display)
from adjustText import adjust_text
m = R["main"]; sh = np.array(m["dim_share"]); Fm, Vm = A["F"], A["V"]; s2 = A["s2"]
fig = plt.figure(figsize=(15, 8.2)); gsp = fig.add_gridspec(2, 2, height_ratios=[1, 7], width_ratios=[1, 1.05], hspace=.08, wspace=.32)
axs_, axl, axb = fig.add_subplot(gsp[0, 0]), fig.add_subplot(gsp[1, 0]), fig.add_subplot(gsp[:, 1])
# left: dimension 1 alone (communities on a strip, topics as lollipops on the same axis; topic values rescaled by one factor)
top1 = np.argsort(-Vm[:, 0] ** 2)[:16]; top1 = top1[np.argsort(Vm[top1, 0])]
sc1 = np.abs(Fm[:, 0]).max() / np.abs(Vm[:, 0]).max()
for k in range(K):
    axs_.scatter(Fm[k, 0], 0, s=200, marker="s", color=COL[k], edgecolor="white", lw=2, zorder=3)
    nb = [j for j in range(K) if j != k and abs(Fm[j, 0] - Fm[k, 0]) < .04]
    ha = "center" if not nb else ("right" if Fm[k, 0] < Fm[nb[0], 0] else "left")
    axs_.text(Fm[k, 0], .55, f"c{k}", ha=ha, va="bottom", fontsize=11, fontweight="bold")
axs_.axhline(0, color="#cccccc", lw=.8); axs_.set_ylim(-.6, 1.6); axs_.set_yticks([]); axs_.set_xticks([])
for s_ in ("top", "right", "left", "bottom"): axs_.spines[s_].set_visible(False)
axs_.set_title(f"Dimension 1 ({100 * sh[0]:.0f} % of tau): communities (squares) and the 16 topics with the largest contributions", fontsize=9.5, loc="left")
for yi, j in enumerate(top1):
    axl.plot([0, sc1 * Vm[j, 0]], [yi, yi], color="#9a9a9a", lw=1.2); axl.scatter(sc1 * Vm[j, 0], yi, s=10 + .5 * nt[j], color="#7a7a7a", zorder=3)
axl.set_yticks(range(len(top1))); axl.set_yticklabels([f"{topics[j]} ({nt[j]}; {100 * Vm[j, 0] ** 2:.0f} %)" for j in top1], fontsize=7.8)
axl.axvline(0, color="#cccccc", lw=.8); lim = 1.12 * max(np.abs(Fm[:, 0]).max(), np.abs(sc1 * Vm[top1, 0]).max())
axl.set_xlim(-lim, lim); axs_.set_xlim(-lim, lim)
axl.set_xlabel("dimension 1 coordinate (communities: principal; topics: standard, rescaled)\ncommunity and topic on the same side = more of the community's articles on that topic than in all communities")
for s_ in ("top", "right"): axl.spines[s_].set_visible(False)
# right: dimensions 2-3 biplot, equal scales
ctr = s2[1] * Vm[:, 1] ** 2 + s2[2] * Vm[:, 2] ** 2; top = np.argsort(-ctr)[:12]
sc = 0.95 * np.abs(Fm[:, 1:3]).max() / np.abs(Vm[top][:, 1:3]).max()
axb.axhline(0, color="#cccccc", lw=.8); axb.axvline(0, color="#cccccc", lw=.8)
rest = np.setdiff1d(np.arange(J), top)
axb.scatter(sc * Vm[rest, 1], sc * Vm[rest, 2], s=6 + .5 * nt[rest], color="#cfcfcf", lw=0, zorder=1)
texts = []
for j in top:
    axb.annotate("", xy=(sc * Vm[j, 1], sc * Vm[j, 2]), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#7a7a7a", lw=1), zorder=2)
    texts.append(axb.text(sc * Vm[j, 1], sc * Vm[j, 2], f"{topics[j]} ({nt[j]})", fontsize=7.8, color="#333333"))
for k in range(K):
    axb.scatter(Fm[k, 1], Fm[k, 2], s=220, color=COL[k], edgecolor="white", lw=2, zorder=4, marker="s")
    texts.append(axb.text(Fm[k, 1], Fm[k, 2], f"  c{k}", fontsize=12, fontweight="bold", color="#1a1a1a", zorder=5))
ext = 1.25 * max(np.abs(Fm[:, 1:3]).max(), np.abs(sc * Vm[top][:, 1:3]).max())
axb.set_xlim(-ext, ext); axb.set_ylim(-ext, ext); axb.set_aspect("equal")
adjust_text(texts, x=np.r_[sc * Vm[top, 1], Fm[:, 1]], y=np.r_[sc * Vm[top, 2], Fm[:, 2]], ax=axb, expand=(1.15, 1.4),
            arrowprops=dict(arrowstyle="-", color="#aaaaaa", lw=.4))
axb.set_xlabel(f"dimension 2 ({100 * sh[1]:.0f} % of tau)"); axb.set_ylabel(f"dimension 3 ({100 * sh[2]:.0f} % of tau)")
axb.set_title("Dimensions 2–3 (equal scales): arrows = the 12 topics with the largest contributions in this plane\n"
              "project a community onto an arrow: further along it = larger share of the community's articles on the topic\n"
              "(beyond what dimension 1 gives); arrows rescaled by one common factor; grey dots = other topics", fontsize=9, loc="left")
for s_ in ("top", "right"): axb.spines[s_].set_visible(False)
fig.suptitle(f"Non-symmetric correspondence analysis, community → primary topic: stable main community articles with a certain main topic "
             f"(n {n}, {J} topics; topic n in brackets)", fontsize=10.5)
plt.savefig(FIG + "openalex_rl705_nsca_map.png", dpi=130, bbox_inches="tight"); plt.close()

order = np.lexsort((-diff.max(0), np.argmax(diff, 0)))  # grouped by community with the largest difference, then by size of that difference
cmap = LinearSegmentedColormap.from_list("dv", ["#2166AC", "#F2F2F2", "#B2182B"])
lr = np.log2(np.clip(ratio, 1 / 8, 8))
fig, ax = plt.subplots(figsize=(8.2, 2.2 + 0.205 * J))
im = ax.imshow(lr[:, order].T, cmap=cmap, vmin=-3, vmax=3, aspect="auto")
for yi, j in enumerate(order):
    for k in range(K):
        fl = (k, topics[j]) in step1 and step1[(k, topics[j])]["flagged"]
        ax.text(k, yi, f"{100 * T[k, j] / nk[k]:.1f}", ha="center", va="center", fontsize=6.8,
                color="white" if abs(lr[k, j]) > 1.9 else "#1a1a1a", fontweight="bold" if fl else "normal")
        if fl: ax.add_patch(plt.Rectangle((k - .5, yi - .5), 1, 1, fill=False, ec="#1a1a1a", lw=1.1))
ax.set_xticks(range(K)); ax.set_xticklabels([f"c{k}\n(n {nk[k]})" for k in range(K)]); ax.xaxis.tick_top()
ax.set_yticks(range(J)); ax.set_yticklabels([f"{topics[j]} ({nt[j]})" for j in order], fontsize=7)
cb = fig.colorbar(im, ax=ax, fraction=.04, pad=.02, ticks=[-3, -2, -1, 0, 1, 2, 3], shrink=.3)
cb.ax.set_yticklabels(["≤1/8", "1/4", "1/2", "1", "2", "4", "≥8"]); cb.set_label("observed ÷ chance-expected count")
ax.set_title("Primary topics of stable main community articles\nwith a certain main topic (all 87 topics; topic n in brackets)\n"
             "cell: % of the community's articles; colour: observed ÷ chance-expected\nbox: flagged in step 1 (only the 31 tested topics)\n"
             "topics grouped by the community with the largest\ndifference in percentage points", fontsize=8.5, loc="left")
for s_ in ax.spines.values(): s_.set_visible(False)
plt.tight_layout(); plt.savefig(FIG + "openalex_rl705_heatmap.png", dpi=120); plt.close()

# ---- report
L = ["# Non-symmetric correspondence analysis, community → primary topic (RL-705 part 2)", "",
     f"Stable main community articles with a certain main topic: {n} (c0–c3 {nk.tolist()}); primary topics: {J}.",
     f"tau(topic | community) {t_tc:.4f}; shuffle null mean {m['tau_tc_null_mean']:.4f}, 95th {m['tau_tc_null_95']:.4f}, p {m['tau_tc_p']:.4f}; "
     f"formula chance {(K - 1) / (n - 1):.4f}; Light–Margolin C {C1:.1f}, df {df1}.",
     f"tau(community | topic) {t_ct:.4f}; shuffle null mean {m['tau_ct_null_mean']:.4f}, 95th {m['tau_ct_null_95']:.4f}, p {m['tau_ct_p']:.4f}; "
     f"formula chance {(J - 1) / (n - 1):.4f}; Light–Margolin C {C2:.1f}, df {df2}.",
     "Dimensions (tau of the dimension; share of tau; shuffle null mean / 95th of the d-th dimension; p): " + "; ".join(
         f"dim {d + 1}: {A['tau_dim'][d]:.4f}, {100 * sh[d]:.1f} %, {m['tau_dim_null_mean'][d]:.4f} / {m['tau_dim_null_95'][d]:.4f}, p {m['tau_dim_p'][d]:.4f}" for d in range(3)),
     "Communities, principal coordinates (dim 1, 2, 3) and contribution to dims 1–3 (%): " + "; ".join(
         f"c{k} ({Fm[k, 0]:+.3f}, {Fm[k, 1]:+.3f}, {Fm[k, 2]:+.3f}; {100 * A['uctr'][k, 0]:.0f}/{100 * A['uctr'][k, 1]:.0f}/{100 * A['uctr'][k, 2]:.0f})" for k in range(K)), "",
     "Topics sorted by contribution to dim 1 + dim 2 + dim 3 (V^2, % of each dimension):", "",
     "| Topic | n | step-1 pattern c0 c1 c2 c3 | diff pp c0 | diff pp c1 | diff pp c2 | diff pp c3 | ratio c0 | ratio c1 | ratio c2 | ratio c3 | V1 | V2 | V3 | ctr 1 % | ctr 2 % | ctr 3 % |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for j in np.argsort(-(Vm[:, :3] ** 2 * A["s2"][:3]).sum(1)):
    t = topics[j]
    L.append(f"| {t} | {nt[j]} | {m['pattern'][t]} | " + " | ".join(f"{diff[k, j]:+.1f} [{dlo[k, j]:+.1f}, {dhi[k, j]:+.1f}]" for k in range(K)) + " | "
             + " | ".join(f"{ratio[k, j]:.2f} [{rlo[k, j]:.2f}, {rhi[k, j]:.2f}]" for k in range(K))
             + f" | {Vm[j, 0]:+.3f} | {Vm[j, 1]:+.3f} | {Vm[j, 2]:+.3f} | {100 * Vm[j, 0] ** 2:.1f} | {100 * Vm[j, 1] ** 2:.1f} | {100 * Vm[j, 2] ** 2:.1f} |")
L += ["", "Persistence (stricter thresholds; topic list of θ 0.5; dims sign-aligned through community coordinates): " + "; ".join(
      f"θ {th}: n {v['n']} {v['per_community']}, topics present {v['topics_present']}, tau(t|c) {v['tau_topic_given_community']:.4f}, tau(c|t) "
      f"{v['tau_community_given_topic']:.4f}, shares " + ", ".join(f"{100 * x:.1f} %" for x in v["dim_share"])
      + ", topic coordinate r " + "/".join(f"{x:.3f}" for x in v["corr_topic_coord"]) + ", community coordinate r " + "/".join(f"{x:.3f}" for x in v["corr_community_coord"])
      for th, v in R["persistence"].items())]
open(O + "nsca_rl705.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[:9])); print("\n".join(L[-1:]))
