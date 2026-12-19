"""RL-709: simple correspondence analysis (CA) and non-symmetric correspondence analysis (NSCA) side by side, on the same table, for the note
fullscale_pipeline/m1/reports/openalex_ca_vs_nsca/README.md (owner's colleagues choose the main and the supplementary method).
Table (from RL-705, nsca_rl705.json): rows = the 4 main communities c0-c3 of stable main community articles with a certain main topic
(1,143 articles), columns = their 87 OpenAlex primary topics, cell = number of articles.
Both methods decompose the same differences d_kt = T_kt / n_k - c_t (share of the articles whose main community is k that have primary topic t,
minus the share of all 1,143 articles with that topic), each row weighted by r_k = n_k / n:
  NSCA (Lauro & D'Ambra 1984; Kroonenberg & Lombardo 1999): cell d_kt;           total inertia sum_k r_k sum_t d_kt^2
  simple CA (Greenacre 2007/2017):                         cell d_kt / sqrt(c_t); total inertia sum_k r_k sum_t d_kt^2 / c_t = chi^2 / n
SVD of diag(sqrt r) * cells = U S V'. Rows: principal coordinates F = diag(r^-1/2) U S. Topics: V (for NSCA the standard coordinates; for CA the
contribution coordinates of Greenacre 2013, JCGS 22(1) 107-122). In both, F V' = the cells, and V_td^2 = topic t's share of dimension d's
principal inertia. CA dimension signs aligned to NSCA through the row coordinates (signs are arbitrary).
Descriptive only: no new test. The NSCA shuffle yardsticks are read from nsca_rl705.json; none exist for simple CA on 87 topics.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_ca_vs_nsca_rl709.py   (a few seconds)
  -> figures reports/openalex_ca_vs_nsca/fig{1..4}_*.png; numbers RDS _analysis/openalex_rl709/ca_vs_nsca_rl709.json"""
import os, json
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from adjustText import adjust_text
RA = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4/_analysis/"; O = RA + "openalex_rl709/"; os.makedirs(O, exist_ok=True)
FIG = "reports/openalex_ca_vs_nsca/"; os.makedirs(FIG, exist_ok=True)
COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]; K = 4
S705 = json.load(open(RA + "openalex_rl705/nsca_rl705.json")); m5 = S705["main"]; topics = S705["topics"]
S700 = json.load(open(RA + "openalex_rl700/scan_rl700.json"))["schemes"]["certain | topics (primary)"]["rows"]
step1 = {(r["community"], r["label"]): r for r in S700}
T = np.array(m5["counts"]); n = T.sum(); nk = T.sum(1); nt = T.sum(0).astype(int); r = nk / n; c = nt / n; J = len(topics)
Dlt = T / nk[:, None] - c                                    # d_kt
cells = {"NSCA": Dlt, "CA": Dlt / np.sqrt(c)}

def decompose(C):
    u, s, vt = np.linalg.svd(np.sqrt(r)[:, None] * C, full_matrices=False)
    F = u * s / np.sqrt(r)[:, None]; V = vt.T
    assert np.allclose(F @ V.T, C)
    return dict(F=F[:, :3], V=V[:, :3], lam=s[:3] ** 2, total=float((s ** 2).sum()), rowctr=(u ** 2)[:, :3])
R = {k: decompose(v) for k, v in cells.items()}
for d in range(3):                                           # align CA signs to NSCA
    if (R["CA"]["F"][:, d] * R["NSCA"]["F"][:, d]).sum() < 0: R["CA"]["F"][:, d] *= -1; R["CA"]["V"][:, d] *= -1
assert np.isclose(R["CA"]["total"] * n, (((T - np.outer(nk, nt) / n) ** 2) / (np.outer(nk, nt) / n)).sum())
small = nt < 10
out = dict(n=int(n), per_community=nk.astype(int).tolist(), topics=J, topics_small=int(small.sum()), articles_small=int(nt[small].sum()),
           chance_total_inertia_CA=float((K - 1) * (J - 1) / n), chance_tau_NSCA=float((K - 1) / (n - 1)), tau_NSCA=m5["tau_topic_given_community"],
           den_tau=float(1 - (c ** 2).sum()), nsca_dim_null95_tau=m5["tau_dim_null_95"])
for k, A in R.items():
    out[k] = dict(total_inertia=A["total"], lam=A["lam"].tolist(), share=(A["lam"] / A["total"]).tolist(), F=A["F"].tolist(), rowctr=A["rowctr"].tolist(),
                  small_share_of_total=float((r[:, None] * cells[k][:, small] ** 2).sum() / A["total"]),
                  small_share_of_dim=[float((A["V"][small, d] ** 2).sum()) for d in range(3)],
                  top_topics=[[(topics[j], int(nt[j]), float(A["V"][j, d] ** 2)) for j in np.argsort(-A["V"][:, d] ** 2)[:8]] for d in range(3)])
json.dump(out, open(O + "ca_vs_nsca_rl709.json", "w"), indent=1)

# ---------- maps (identical design for both methods)
def draw_map(A, method, fname, proj_text):
    Fm, Vm, lam = A["F"], A["V"], A["lam"]; sh = lam / A["total"]
    fig = plt.figure(figsize=(19, 8.4)); gsp = fig.add_gridspec(2, 2, height_ratios=[1, 7], width_ratios=[1, 1.55], hspace=.08, wspace=.30)
    axs_, axl, axb = fig.add_subplot(gsp[0, 0]), fig.add_subplot(gsp[1, 0]), fig.add_subplot(gsp[:, 1])
    top1 = np.argsort(-Vm[:, 0] ** 2)[:16]; top1 = top1[np.argsort(Vm[top1, 0])]
    sc1 = np.abs(Fm[:, 0]).max() / np.abs(Vm[top1, 0]).max()
    for k in range(K):
        axs_.scatter(Fm[k, 0], 0, s=130, marker="s", color=COL[k], edgecolor="white", lw=2, zorder=3)
        nb = [j for j in range(K) if j != k and abs(Fm[j, 0] - Fm[k, 0]) < .06 * np.abs(Fm[:, 0]).max()]
        ha = "center" if not nb else ("right" if Fm[k, 0] < Fm[nb[0], 0] else "left")
        axs_.text(Fm[k, 0], .55, f"c{k}", ha=ha, va="bottom", fontsize=11, fontweight="bold")
    axs_.axhline(0, color="#cccccc", lw=.8); axs_.set_ylim(-.6, 1.6); axs_.set_yticks([]); axs_.set_xticks([])
    for s_ in ("top", "right", "left", "bottom"): axs_.spines[s_].set_visible(False)
    axs_.set_title(f"Dimension 1 ({100 * sh[0]:.1f} % of total inertia). Squares: articles whose main community is c0, c1, c2, c3.\n"
                   f"Below: the 16 topics with the largest shares of dimension 1's principal inertia", fontsize=9.3, loc="left")
    for yi, j in enumerate(top1):
        axl.plot([0, sc1 * Vm[j, 0]], [yi, yi], color="#9a9a9a", lw=1.2); axl.scatter(sc1 * Vm[j, 0], yi, s=10 + .5 * nt[j], color="#7a7a7a", zorder=3)
    axl.set_yticks(range(len(top1))); axl.set_yticklabels([f"{topics[j]} ({nt[j]} art.; {100 * Vm[j, 0] ** 2:.1f} %)" for j in top1], fontsize=7.8)
    axl.axvline(0, color="#cccccc", lw=.8); lim = 1.12 * max(np.abs(Fm[:, 0]).max(), np.abs(sc1 * Vm[top1, 0]).max())
    axl.set_xlim(-lim, lim); axs_.set_xlim(-lim, lim)
    axl.set_xlabel("dimension 1 coordinate (squares: principal coordinates; topics: rescaled by one factor)\n"
                   f"square and topic on the same side of 0: {proj_text}")
    for s_ in ("top", "right"): axl.spines[s_].set_visible(False)
    ctr = lam[1] * Vm[:, 1] ** 2 + lam[2] * Vm[:, 2] ** 2; top = np.argsort(-ctr)[:12]
    sc = 0.95 * np.abs(Fm[:, 1:3]).max() / np.abs(Vm[top][:, 1:3]).max()
    rest = np.setdiff1d(np.arange(J), top)
    axb.scatter(sc * Vm[rest, 1], sc * Vm[rest, 2], s=6 + .5 * nt[rest], color="#cfcfcf", lw=0, zorder=1)
    ext = 1.25 * max(np.abs(Fm[:, 1:3]).max(), np.abs(sc * Vm[top][:, 1:3]).max())
    axb.plot([-ext, ext], [0, 0], color="#cccccc", lw=.8); axb.plot([0, 0], [-ext, ext], color="#cccccc", lw=.8)
    for j in top:
        axb.annotate("", xy=(sc * Vm[j, 1], sc * Vm[j, 2]), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#7a7a7a", lw=1), zorder=2)
    for k in range(K):
        axb.text(Fm[k, 1], Fm[k, 2], f"c{k}", fontsize=10, fontweight="bold", color="white", ha="center", va="center", zorder=5,
                 bbox=dict(boxstyle="square,pad=0.5", fc=COL[k], ec="white", lw=2))
    # topic labels in the empty margins beside the plotting area, stacked without overlap, leader lines to the arrow tips
    W = 2.0; gap = .085 * ext
    for side in (1, -1):
        js = [j for j in top if np.sign(Vm[j, 1]) == side or (Vm[j, 1] == 0 and side == 1)]
        js = sorted(js, key=lambda j: Vm[j, 2]); ys = [sc * Vm[j, 2] for j in js]
        for a in range(1, len(ys)): ys[a] = max(ys[a], ys[a - 1] + gap)
        over = (ys[-1] - .95 * ext) if ys else 0
        if over > 0: ys = [y - over for y in ys]
        for a in range(len(ys) - 2, -1, -1): ys[a] = min(ys[a], ys[a + 1] - gap)
        for jj, y in zip(js, ys):
            xl = side * 1.08 * ext
            axb.plot([sc * Vm[jj, 1], xl - side * .02 * ext], [sc * Vm[jj, 2], y], color="#b5b5b5", lw=.5, zorder=1)
            axb.text(xl, y, f"{topics[jj]} ({nt[jj]})", fontsize=7.8, color="#333333", va="center", ha="left" if side > 0 else "right")
    axb.set_xlim(-W * ext, W * ext); axb.set_ylim(-ext, ext); axb.set_aspect("equal")
    axb.set_xticks([]); axb.set_yticks([])
    for s_ in axb.spines.values(): s_.set_visible(False)
    axb.set_title(f"Horizontal line: dimension 2 ({100 * sh[1]:.1f} % of total inertia); vertical line: dimension 3 ({100 * sh[2]:.1f} %); equal scales.\n"
                  "Arrows: the 12 topics with the largest shares of the principal inertia\n"
                  "of dimensions 2 and 3 together; grey dots: the other topics; all topic positions rescaled by one factor;\n"
                  "exact coordinates in the note's tables.\n"
                  f"Project a square onto an arrow: further along it = {proj_text.split(' (')[0]},\nbeyond what dimension 1 already shows", fontsize=8.8, loc="left")
    fig.suptitle(f"{method}: rows = main community, columns = primary topic. {int(n)} stable main community articles with a certain main topic, "
                 f"{J} topics (number of articles in brackets)", fontsize=10.5)
    plt.savefig(FIG + fname, dpi=130, bbox_inches="tight"); plt.close()

draw_map(R["CA"], "Simple correspondence analysis", "fig1_simple_ca_map.png",
         "higher share of these articles on the topic than among all 1,143 articles\n(difference divided by the square root of the topic's overall share)")
draw_map(R["NSCA"], "Non-symmetric correspondence analysis (main community predicts primary topic)", "fig2_nsca_map.png",
         "higher share of these articles on the topic than among all 1,143 articles\n(difference in percentage points)")

# ---------- heatmaps: same topic order everywhere (grouped by the main community with the largest difference, then by its size)
order = np.lexsort((-Dlt.max(0), np.argmax(Dlt, 0)))
cmap = LinearSegmentedColormap.from_list("dv", ["#2166AC", "#F2F2F2", "#B2182B"])
ylab = [f"{topics[j]} ({nt[j]})" for j in order]
fig, axs = plt.subplots(1, 2, figsize=(11.5, 2.6 + 0.205 * J), gridspec_kw=dict(wspace=.05))
for ax, key, fmt, unit, title in [(axs[0], "CA", "{:+.2f}", "difference ÷ √(topic's overall share)", "Simple CA cell value"),
                                  (axs[1], "NSCA", "{:+.1f}", "difference in percentage points", "NSCA cell value")]:
    V_ = cells[key][:, order].T * (100 if key == "NSCA" else 1); vm = np.abs(V_).max()
    im = ax.imshow(V_, cmap=cmap, vmin=-vm, vmax=vm, aspect="auto")
    for yi in range(J):
        for k in range(K):
            ax.text(k, yi, fmt.format(V_[yi, k]), ha="center", va="center", fontsize=6.3, color="white" if abs(V_[yi, k]) > .6 * vm else "#1a1a1a")
    ax.set_xticks(range(K)); ax.set_xticklabels([f"c{k}\n({int(nk[k])} art.)" for k in range(K)]); ax.xaxis.tick_top()
    ax.set_yticks(range(J)); ax.set_yticklabels(ylab if key == "CA" else [], fontsize=7)
    cb = fig.colorbar(im, ax=ax, orientation="horizontal", fraction=.012, pad=.01, aspect=30); cb.set_label(unit, fontsize=8)
    ax.set_title(f"{title}\n({unit})", fontsize=9)
    for s_ in ax.spines.values(): s_.set_visible(False)
fig.suptitle("Cell values each method decomposes, for all 87 primary topics (number of articles in brackets).\n"
             "Difference = share of the articles whose main community is c0…c3 that have the topic, minus the share of all 1,143 articles with it.\n"
             "Topics grouped by the main community with the largest difference, then by the size of that difference.", fontsize=9, x=.02, ha="left", y=1.0)
fig.subplots_adjust(top=1 - 1.6 / (2.6 + 0.205 * J)); plt.savefig(FIG + "fig3_cell_values_heatmap.png", dpi=120, bbox_inches="tight"); plt.close()

E = np.outer(nk, nt) / n; ratio = T / E; lr = np.log2(np.clip(ratio, 1 / 8, 8))
fig, ax = plt.subplots(figsize=(8.2, 2.6 + 0.205 * J))
im = ax.imshow(lr[:, order].T, cmap=cmap, vmin=-3, vmax=3, aspect="auto")
for yi, j in enumerate(order):
    for k in range(K):
        fl = (k, topics[j]) in step1 and step1[(k, topics[j])]["flagged"]
        ax.text(k, yi, f"{100 * T[k, j] / nk[k]:.1f}", ha="center", va="center", fontsize=6.8,
                color="white" if abs(lr[k, j]) > 1.9 else "#1a1a1a", fontweight="bold" if fl else "normal")
        if fl: ax.add_patch(plt.Rectangle((k - .5, yi - .5), 1, 1, fill=False, ec="#1a1a1a", lw=1.1))
ax.set_xticks(range(K)); ax.set_xticklabels([f"c{k}\n({int(nk[k])} art.)" for k in range(K)]); ax.xaxis.tick_top()
ax.set_yticks(range(J)); ax.set_yticklabels(ylab, fontsize=7)
cb = fig.colorbar(im, ax=ax, fraction=.04, pad=.02, ticks=[-3, -2, -1, 0, 1, 2, 3], shrink=.3)
cb.ax.set_yticklabels(["≤1/8", "1/4", "1/2", "1", "2", "4", "≥8"]); cb.set_label("observed ÷ expected number of articles")
ax.set_title("Observed ÷ expected number of articles, all 87 primary topics\n(the same quantity for both methods)\n"
             "expected = number if main community and primary topic\nwere unrelated\n"
             "cell text: % of the articles whose main community is\nc0…c3 that have the topic\n"
             "box: cell flagged by the earlier per-cell test (only the 31\ntopics that are the primary topic of ≥ 10 of the 1,871 articles\nwith a certain main topic were tested)", fontsize=8.5, loc="left")
for s_ in ax.spines.values(): s_.set_visible(False)
plt.tight_layout(); plt.savefig(FIG + "fig4_observed_expected_heatmap.png", dpi=120); plt.close()

for k in ("CA", "NSCA"):
    o = out[k]; print(k, "total", round(o["total_inertia"], 4), "lam", np.round(o["lam"], 4), "share %", np.round(100 * np.array(o["share"]), 1),
                      "small share of total %", round(100 * o["small_share_of_total"], 1), "small share of dims %", np.round(100 * np.array(o["small_share_of_dim"]), 1))
    print("  F\n", np.round(np.array(o["F"]), 3), "\n  rowctr %\n", np.round(100 * np.array(o["rowctr"]), 1))
    for d in range(3): print("  dim", d + 1, [(t[:30], nn, round(100 * v, 1)) for t, nn, v in o["top_topics"][d][:6]])
print({k: out[k] for k in ("chance_total_inertia_CA", "chance_tau_NSCA", "tau_NSCA", "den_tau", "nsca_dim_null95_tau", "topics_small", "articles_small")})
