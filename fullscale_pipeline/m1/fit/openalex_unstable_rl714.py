"""RL-714: topic profile of unstable main community articles (owner approved 2026-12-20: "yes, run the topic profile of unstable articles";
proposed in the reply after RL-713). Descriptive only: no significance test (tests to be discussed with the owner first); 95 % bootstrap
intervals as in all earlier tables.
Articles: articles with a certain main topic (OpenAlex primary-topic score >= 0.5). Stable main community articles: highest membership share
>= 0.5 and stability >= 0.8 (1,143). Unstable main community articles: highest membership share >= 0.5 and stability < 0.8 (697).
Main community = highest membership share; second community = second-highest membership share in the reported fit (approach 1 seed 97).
Check: the alternative main community = the community, other than the main one, that is most often the article's main community in the other
94 dominant-mode fits (communities aligned to seed 97 by Hungarian matching on weighted columns, as for stability, RL-693).
  1  Per main community k: primary-topic shares of unstable vs stable articles whose main community is k; difference in percentage points.
  2  Supplementary rows: articles whose main community is k (unstable) placed in the RL-709 NSCA and simple CA maps of the stable table
     (87 topics). Profile over the 87 topics (articles on other topics left out), cell = profile - c (NSCA) or (profile - c)/sqrt(c)
     (simple CA), coordinate = cell . V. Same rule that gives the stable rows' coordinates.
  3  Position between main and second community: for unstable articles with main community k and second community j (groups with >= 20
     articles), lambda = <x - s_k, s_j - s_k> / |s_j - s_k|^2, x = their profile, s_k / s_j = profiles of stable articles whose main community
     is k / j, over the 87 topics; inner product unweighted (NSCA geometry) or weighted by 1/c_t (simple CA geometry). 0 = like stable
     articles of the main community, 1 = like those of the second community. v_k = sum_t w_t p_t (1 - p_t) / (m_k - 1) estimates the
     sampling noise of s_k (m_k its articles), which otherwise biases lambda towards v_k / (v_k + v_j), i.e. about 0.5 (strongly so with 1/c_t
     weights); uncorrected values reported beside. Reference: lambda of the profile of all 1,143 stable articles. Also with the alternative
     main community (check). Also NSCA tau (topic | main community) of the unstable table, with its chance value (K-1)/(n-1).
Bootstrap: 2,000 resamples of articles within each stable row and each unstable group.
Usage (fullscale_pipeline/m1): PYTHONPATH=. python fit/openalex_unstable_rl714.py
  -> RDS _analysis/openalex_rl714/unstable_rl714.{json,md} (+ alt_main_counts.npz cache); figures
     fit/results/stage0/provisional_plots/openalex_rl714_{maps,lambda}.png (provisional) and, for the note (owner 2026-12-20),
     reports/openalex_ca_vs_nsca/fig7_unstable_maps.png, fig8_unstable_position.png. Position measure approved by the owner 2026-12-20."""
import os, json, glob
from collections import Counter
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from fit import data as D, measures as M
from fit.aggregate import load_fit, load_UZ
ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits/stage4"; RA = ROOT + "/_analysis/"; O = RA + "openalex_rl714/"; os.makedirs(O, exist_ok=True)
FIG = "fit/results/stage0/provisional_plots/"; SEED = 97; K = 4; GATE = 0.8; NBOOT = 2000; MINN = 20
MINOR = {11, 31, 72, 79, 89}; rng = np.random.default_rng(7141); COL = ["#0072B2", "#E69F00", "#009E73", "#CC79A7"]

dirs = {}
for d in glob.glob(ROOT + "/*/"):
    if os.path.exists(d + "spec.json"):
        j = json.load(open(d + "spec.json"))["job"]
        if j["approach"] == 1 and not (j.get("arm") or {}).get("swap"): dirs[j["seed"]] = d
assert len(dirs) == 100
def wm(seed):
    f = load_fit(dirs[seed]); assert f["result"]["converged"]; U, Z = load_UZ(dirs[seed])
    return U, M.weighted_memberships(U, Z, {r: tuple(v) for r, v in f["result"]["relations"].items()})
U0, W0 = wm(SEED); P = W0["article"]["P"]
H = np.load(RA + "openalex_rl694/stability.npz")["article"]
main = P.argmax(1); top = P.max(1); second = np.argsort(P, 1)[:, -2]
CACHE = O + "alt_main_counts.npz"
if os.path.exists(CACHE): CNT = np.load(CACHE)["counts"]
else:
    CNT = np.zeros((len(P), K), int); n = 0
    for s in sorted(set(dirs) - MINOR - {SEED}):
        _, W2 = wm(s); perm = M.match(W0, W2, list(U0)); n += 1
        np.add.at(CNT, (np.arange(len(P)), W2["article"]["P"][:, perm].argmax(1)), 1)
    assert n == 94; np.savez_compressed(CACHE, counts=CNT)
assert np.allclose(CNT[np.arange(len(P)), main] / 94, H)
C2 = CNT.copy(); C2[np.arange(len(P)), main] = -1; alt = C2.argmax(1); alt_share = C2.max(1) / 94

I = json.load(open(D.BUILD_A + "index.json"))
src = open("../corpus_statistics/subset_candidates.py").read(); ns = {}; exec(src[:src.index("GENERIC =")], ns); TOP = ns["TOP"]
WC = json.load(open(RA + "openalex_rl694/works_concepts.json")); art_w = [WC["pmcid_to_work"][p] for p in I["articles"]]
prim = np.array([TOP[w]["primary"]["name"] for w in art_w]); certain = np.array([TOP[w]["primary"]["score"] >= 0.5 for w in art_w])
ST = (top >= .5) & (H >= GATE) & certain; UN = (top >= .5) & (H < GATE) & certain
S705 = json.load(open(RA + "openalex_rl705/nsca_rl705.json")); topics = S705["topics"]; TI = {t: j for j, t in enumerate(topics)}; J = len(topics)
S709 = json.load(open(RA + "openalex_rl709/ca_vs_nsca_rl709.json"))
print("stable", ST.sum(), "unstable", UN.sum())

# stable table and decomposition (as RL-709, signs aligned to NSCA)
def counts(idx):
    v = np.zeros(J)
    for t in prim[idx]:
        if t in TI: v[TI[t]] += 1
    return v
gS = [np.where(ST & (main == k))[0] for k in range(K)]; T = np.array([counts(x) for x in gS]); assert T.sum() == 1143
n = T.sum(); nk = T.sum(1); r = nk / n; c = T.sum(0) / n
Wt = {"NSCA": np.ones(J), "CA": 1 / c}
def decompose(C):
    u, s, vt = np.linalg.svd(np.sqrt(r)[:, None] * C, full_matrices=False); return u * s / np.sqrt(r)[:, None], vt.T
Dc = {"NSCA": lambda p: p - c, "CA": lambda p: (p - c) / np.sqrt(c)}
R = {}
for m in ("NSCA", "CA"):
    F, V = decompose(Dc[m](T / nk[:, None])); F, V = F[:, :3], V[:, :3]
    for d in range(3):
        if m == "CA" and (F[:, d] * np.array(S709["NSCA"]["F"])[:, d]).sum() < 0: F[:, d] *= -1; V[:, d] *= -1
    assert np.allclose(F, np.array(S709[m]["F"]), atol=1e-9), m
    R[m] = dict(F=F, V=V)
coord = lambda m, p: Dc[m](p) @ R[m]["V"]

out = dict(n_stable=int(ST.sum()), n_unstable=int(UN.sum()), stable_per_main=[len(x) for x in gS])
gU = [np.where(UN & (main == k))[0] for k in range(K)]; out["unstable_per_main"] = [len(x) for x in gU]
out["unstable_outside_87"] = [int(sum(t not in TI for t in prim[x])) for x in gU]
out["second_vs_alt_agree"] = float((second[UN] == alt[UN]).mean())
out["alt_share_median_unstable"] = float(np.median(alt_share[UN])); out["stability_median_unstable"] = float(np.median(H[UN]))
out["pairs_second"] = {f"c{k}->c{j}": int(((main[UN] == k) & (second[UN] == j)).sum()) for k in range(K) for j in range(K) if j != k}
out["pairs_alt"] = {f"c{k}->c{j}": int(((main[UN] == k) & (alt[UN] == j)).sum()) for k in range(K) for j in range(K) if j != k}

# 1 topic shares, unstable vs stable per main community (all topics of the 1,840 articles)
allt = sorted(set(prim[ST | UN])); AI = {t: j for j, t in enumerate(allt)}
def shares(idx):
    v = np.zeros(len(allt)); np.add.at(v, [AI[t] for t in prim[idx]], 1); return v / max(len(idx), 1)
part1 = []
for k in range(K):
    sS, sU = shares(gS[k]), shares(gU[k]); d = 100 * (sU - sS)
    bt = np.array([100 * (shares(rng.choice(gU[k], len(gU[k]))) - shares(rng.choice(gS[k], len(gS[k])))) for _ in range(NBOOT)])
    lo, hi = np.percentile(bt, 2.5, 0), np.percentile(bt, 97.5, 0)
    tvd = 50 * np.abs(sU - sS).sum()
    o = np.argsort(-np.abs(d))[:8]
    big = [AI[t] for t in ("Mental Health via Writing", "Digital Mental Health Interventions", "Emotion and Mood Recognition", "Social Robot Interaction and HRI")]
    part1.append(dict(k=k, nS=len(gS[k]), nU=len(gU[k]), half_abs_diff_pp=float(tvd),
                      big4=[(allt[j], 100 * sS[j], 100 * sU[j], d[j], lo[j], hi[j]) for j in big],
                      largest=[(allt[j], 100 * sS[j], int(round(sS[j] * len(gS[k]))), 100 * sU[j], int(round(sU[j] * len(gU[k]))), d[j], lo[j], hi[j]) for j in o]))
out["part1"] = part1

# 2 supplementary rows
def prof(idx):
    v = counts(idx); return v / v.sum()
part2 = {}
for m in ("NSCA", "CA"):
    for k in range(K): assert np.allclose(coord(m, prof(gS[k])), R[m]["F"][k])
    sup = np.array([coord(m, prof(x)) for x in gU])
    bt = np.array([[coord(m, prof(rng.choice(x, len(x)))) for x in gU] for _ in range(NBOOT)])
    part2[m] = dict(stable=R[m]["F"].tolist(), unstable=sup.tolist(), lo=np.percentile(bt, 2.5, 0).tolist(), hi=np.percentile(bt, 97.5, 0).tolist())
out["part2"] = part2

# 3 lambda between main and second (or alternative) community
def lam(x, sk, sj, w, vk=0., vj=0.):
    """vk, vj: estimated sampling noise of s_k, s_j (expected squared norm); subtracting them removes the positive bias that the noise
    adds to numerator (vk) and denominator (vk + vj)."""
    e = sj - sk; return float((((x - sk) * e * w).sum() - vk) / ((e * e * w).sum() - vk - vj))
def prof_n(idx):
    v = counts(idx); return v / v.sum(), v.sum()
def noise(pn, w):
    p_, m_ = pn; return float((w * p_ * (1 - p_)).sum() / (m_ - 1))
part3 = {}
for lab, other in (("second", second), ("alt", alt)):
    G = {(k, j): np.where(UN & (main == k) & (other == j))[0] for k in range(K) for j in range(K) if j != k}
    G = {kj: x for kj, x in G.items() if len(x) >= MINN}
    res = {}
    for m in ("NSCA", "CA"):
        w = Wt[m]; wts = np.array([len(G[kj]) for kj in G]); cS = T.sum(0) / n
        def all_lams(sS, xs, corr):
            o_ = [lam(xs[i], sS[k][0], sS[j][0], w, *( (noise(sS[k], w), noise(sS[j], w)) if corr else (0., 0.))) for i, (k, j) in enumerate(G)]
            return o_ + [float((np.array(o_) * wts).sum() / wts.sum())]
        sS0 = [prof_n(x) for x in gS]; xs0 = [prof(x) for x in G.values()]
        obs_raw, obs = all_lams(sS0, xs0, False), all_lams(sS0, xs0, True)
        ref = [lam(cS, sS0[k][0], sS0[j][0], w, noise(sS0[k], w), noise(sS0[j], w)) for (k, j) in G]   # all 1,143 stable articles
        B = []
        for _ in range(NBOOT):
            sS = [prof_n(rng.choice(x, len(x))) for x in gS]; B.append(all_lams(sS, [prof(rng.choice(x, len(x))) for x in G.values()], True))
        B = np.array(B); lo, hi = np.percentile(B, 2.5, 0), np.percentile(B, 97.5, 0)
        res[m] = dict(groups=[(f"c{k}", f"c{j}", len(G[(k, j)]), obs[i], lo[i], hi[i], obs_raw[i], ref[i]) for i, (k, j) in enumerate(G)],
                      pooled=(obs[-1], lo[-1], hi[-1], obs_raw[-1], float((np.array(ref) * wts).sum() / wts.sum())), covered=int(wts.sum()))
    part3[lab] = res
out["part3"] = part3
def tau_tab(gr):
    Tt = np.zeros((K, len(allt)))
    for k, x in enumerate(gr): np.add.at(Tt[k], [AI[t] for t in prim[x]], 1)
    nn = Tt.sum(); rr = Tt.sum(1) / nn; cc = Tt.sum(0) / nn; Pi = Tt / Tt.sum(1, keepdims=True) - cc
    return float((rr[:, None] * Pi ** 2).sum() / (1 - (cc ** 2).sum())), float((K - 1) / (nn - 1))
out["tau_stable_alltopics"], out["tau_chance_stable"] = tau_tab(gS); out["tau_unstable"], out["tau_chance_unstable"] = tau_tab(gU)
json.dump(out, open(O + "unstable_rl714.json", "w"), indent=1, default=float)

# figures (provisional)
fig, axs = plt.subplots(2, 2, figsize=(13, 11))
for row, m in enumerate(("NSCA", "CA")):
    S_, U_, lo, hi = (np.array(part2[m][q]) for q in ("stable", "unstable", "lo", "hi"))
    lamd = np.array(S709[m]["lam"]); sh = 100 * lamd / S709[m]["total_inertia"]
    for col, (a, b) in enumerate(((0, 1), (1, 2))):
        ax = axs[row, col]
        for k in range(K):
            ax.scatter(S_[k, a], S_[k, b], s=150, marker="s", color=COL[k], edgecolor="white", lw=2, zorder=3)
            ax.errorbar(U_[k, a], U_[k, b], xerr=[[U_[k, a] - lo[k, a]], [hi[k, a] - U_[k, a]]], yerr=[[U_[k, b] - lo[k, b]], [hi[k, b] - U_[k, b]]],
                        fmt="o", mfc="white", mec=COL[k], ecolor=COL[k], ms=9, mew=2, lw=1, zorder=4)
            ax.annotate("", xy=(U_[k, a], U_[k, b]), xytext=(S_[k, a], S_[k, b]), arrowprops=dict(arrowstyle="->", color=COL[k], lw=1.3))
            ax.text(S_[k, a], S_[k, b], f"  c{k}", fontsize=11, fontweight="bold", va="bottom")
        ax.axhline(0, color="#cccccc", lw=.8); ax.axvline(0, color="#cccccc", lw=.8)
        ax.set_xlabel(f"dimension {a + 1} ({sh[a]:.1f} % of total inertia)"); ax.set_ylabel(f"dimension {b + 1} ({sh[b]:.1f} %)")
        ax.set_title(f"{'NSCA' if m == 'NSCA' else 'simple CA'}: dimensions {a + 1} and {b + 1}", fontsize=10, loc="left")
        for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
fig.suptitle("Squares: stable main community articles with a certain main topic, by main community c0…c3 (the rows of the note's Figures 1–2).\n"
             "Open circles: unstable main community articles with a certain main topic and the same main community, placed as supplementary rows "
             "(95 % bootstrap intervals).", fontsize=10.5, x=.02, ha="left")
plt.tight_layout(rect=(0, 0, 1, .94)); plt.savefig(FIG + "openalex_rl714_maps.png", dpi=110)
plt.savefig("reports/openalex_ca_vs_nsca/fig7_unstable_maps.png", dpi=110); plt.close()

fig, axs = plt.subplots(1, 2, figsize=(14, 6.5), gridspec_kw=dict(width_ratios=[9, 12]))
for ax, lab in zip(axs, ("second", "alt")):
    gr = part3[lab]["NSCA"]["groups"]; y = np.arange(len(gr))
    for off, m, mk in ((-.15, "NSCA", "o"), (.15, "CA", "s")):
        g_ = part3[lab][m]["groups"]; colr = "#333333" if m == "NSCA" else "#999999"
        ax.errorbar([q[3] for q in g_], y + off, xerr=[[q[3] - q[4] for q in g_], [q[5] - q[3] for q in g_]], fmt=mk, ms=6, color=colr,
                    label=f"{'NSCA' if m == 'NSCA' else 'simple CA'} geometry (95 % bootstrap interval)")
        ax.scatter([q[7] for q in g_], y + off, marker="x", s=40, color=colr, zorder=4,
                   label=f"profile of all 1,143 stable articles, {'NSCA' if m == 'NSCA' else 'simple CA'} geometry")
    ax.set_yticks(y); ax.set_yticklabels([f"main {q[0]}, {'second' if lab == 'second' else 'alternative'} {q[1]} ({q[2]} art.)" for q in gr], fontsize=8.5)
    ax.axvline(0, color="#777777", lw=1); ax.axvline(1, color="#777777", lw=1); ax.axvline(.5, color="#dddddd", lw=.8, ls="--")
    ax.set_xlabel("0 = like stable articles of the main community\n1 = like stable articles of the other community", fontsize=9)
    ax.set_title("Other community = second-highest membership share" if lab == "second" else
                 "Other community = most frequent other main community\nin the 94 other fits", fontsize=9.5, loc="left")
    for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
axs[1].legend(fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(.45, -.16), ncol=2)
fig.suptitle("Unstable main community articles with a certain main topic: position of their topic profile between the stable profile of their main community (0) and "
             "of the other community (1); groups with ≥ 20 articles", fontsize=10, x=.01, ha="left")
plt.tight_layout(rect=(0, 0, 1, .95)); plt.savefig(FIG + "openalex_rl714_lambda.png", dpi=110)
plt.savefig("reports/openalex_ca_vs_nsca/fig8_unstable_position.png", dpi=110); plt.close()

# report
L = [f"# RL-714: topic profile of unstable main community articles", "",
     f"Stable {out['n_stable']} (per main community {out['stable_per_main']}); unstable {out['n_unstable']} ({out['unstable_per_main']}); "
     f"unstable articles on topics outside the 87: {out['unstable_outside_87']}. Second community = alternative main community for "
     f"{100 * out['second_vs_alt_agree']:.1f} % of unstable articles; median stability {out['stability_median_unstable']:.2f}, median share of "
     f"fits with the alternative main community {out['alt_share_median_unstable']:.2f}.", "", f"Pairs (second): {out['pairs_second']}", "",
     f"Pairs (alternative): {out['pairs_alt']}", "",
     f"NSCA tau (topic | main community): stable {out['tau_stable_alltopics']:.4f} (chance {out['tau_chance_stable']:.4f}); unstable "
     f"{out['tau_unstable']:.4f} (chance {out['tau_chance_unstable']:.4f})", "", "## 1 Topic shares", ""]
for p in part1:
    L.append(f"**c{p['k']}** stable {p['nS']}, unstable {p['nU']}; half the sum of absolute differences {p['half_abs_diff_pp']:.1f} pp")
    L += ["", "| Topic | stable % | unstable % | diff pp [95 %] |", "|---|---|---|---|"]
    L += [f"| {t} | {a:.1f} | {b:.1f} | {d:+.1f} [{lo:+.1f}, {hi:+.1f}] |" for t, a, b, d, lo, hi in p["big4"]]
    L += ["", "Largest differences:", "", "| Topic | stable % (n) | unstable % (n) | diff pp [95 %] |", "|---|---|---|---|"]
    L += [f"| {t} | {a:.1f} ({na}) | {b:.1f} ({nb}) | {d:+.1f} [{lo:+.1f}, {hi:+.1f}] |" for t, a, na, b, nb, d, lo, hi in p["largest"]] + [""]
L += ["## 2 Supplementary rows", ""]
for m in ("NSCA", "CA"):
    L += [f"**{m}**", "", "| Row | dim 1 | dim 2 | dim 3 |", "|---|---|---|---|"]
    for k in range(K):
        L.append(f"| stable c{k} | " + " | ".join(f"{v:+.3f}" for v in part2[m]["stable"][k]) + " |")
        L.append(f"| unstable c{k} | " + " | ".join(f"{part2[m]['unstable'][k][d]:+.3f} [{part2[m]['lo'][k][d]:+.3f}, {part2[m]['hi'][k][d]:+.3f}]" for d in range(3)) + " |")
    L.append("")
L += ["## 3 Position between main (0) and other (1) community", ""]
for lab in ("second", "alt"):
    for m in ("NSCA", "CA"):
        q = part3[lab][m]; L += [f"**{lab}, {m}** (covered {q['covered']}): pooled {q['pooled'][0]:.2f} [{q['pooled'][1]:.2f}, {q['pooled'][2]:.2f}] (uncorrected {q['pooled'][3]:.2f}; all stable articles {q['pooled'][4]:.2f})", ""]
        L += [f"- main {a}, other {b}, {nn} articles: {v:.2f} [{lo:.2f}, {hi:.2f}] (uncorrected {raw:.2f}; all stable articles {rf:.2f})" for a, b, nn, v, lo, hi, raw, rf in q["groups"]] + [""]
open(O + "unstable_rl714.md", "w").write("\n".join(L)); print("\n".join(L))
