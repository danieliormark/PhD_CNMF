# RL-629 (2026-12-14): simulation of the mechanics of normalised purity (revision 7 of the stage-4 mode rule; owner: "I approve
# the seven changes and normalised purity"; reviewer's suggestion, normalised_purity_triangulation.md §8 point 9). No fits.
# One facet, n entities, K communities. Seed s: memberships P drawn per entity from a Dirichlet centred on a main
# community (sharpness set so that self-purity is about 0.85, like the fitted facets, or about 0.55, diffuse). Seed t is
# derived from P by a named change; communities of t are matched to s by Hungarian on column cosine (as C3, one facet).
# Per community: normalised purity, cosine, norm ratio, raw purity; whole-solution d = 1 - min normalised purity.
# Cases: identical; seed noise (small re-draw around P); unrelated (independent draw); split k 50/50 and 70/30 (part of
# k's members moved to another community, i.e. a split of k and a merge into the other); merge of two communities into
# one (the freed column holds a weak residue); proportional loss (each member's membership in k halved, the rest spread
# over the other communities); diffuseness (every row mixed with the uniform row, weight 0.3 / 0.6).
# Usage (fullscale_pipeline/m1): python -m fit.normalised_purity_simulation_rl629
import numpy as np
from scipy.optimize import linear_sum_assignment

OUT = "fit/results/stage2/normalised_purity_simulation_rl629.log"
N, K, REPS = 2000, 4, 50


def draw(rng, n, K, conc, main=None):
    main = rng.integers(0, K, n) if main is None else main
    a = np.full((n, K), 0.3); a[np.arange(n), main] += conc
    return np.vstack([rng.dirichlet(r) for r in a]), main


def score(P, Q):
    r, c = linear_sum_assignment(-((P / np.linalg.norm(P, axis=0)).T @ (Q / np.linalg.norm(Q, axis=0))))
    perm = np.empty(K, int); perm[r] = c; Q = Q[:, perm]
    ip = (P * Q).sum(0); a, b = (P ** 2).sum(0), (Q ** 2).sum(0)
    T = P.T @ Q; raw = np.minimum(np.diag(T) / T.sum(1), np.diag(T) / T.sum(0))
    return ip / np.maximum(a, b), ip / np.sqrt(a * b), np.sqrt(np.minimum(a, b) / np.maximum(a, b)), raw


def move(P, rows, src, dst):
    Q = P.copy(); Q[rows, dst] += Q[rows, src]; Q[rows, src] = 0.0
    return Q


def cases(rng, P, main, conc):
    k0, k1 = 0, 1
    mem = np.nonzero(main == k0)[0]
    out = {"identical": P.copy()}
    out["seed noise"] = np.vstack([rng.dirichlet(200 * p + 1e-3) for p in P])
    out["unrelated"] = draw(rng, len(P), K, conc)[0]
    for share in (0.5, 0.3):
        rows = rng.choice(mem, int(share * len(mem)), replace=False)
        out[f"split of k0, {int(100 * (1 - share))}/{int(100 * share)}"] = move(P, rows, k0, k1)
    Q = move(P, np.nonzero(main == k1)[0], k1, k0)              # k1's members merged into k0
    out["merge of k0 and k1"] = Q
    Q = P.copy(); half = Q[:, k0] / 2; Q[:, k0] -= half
    Q[:, 1:] += half[:, None] / (K - 1)
    out["proportional loss: k0 halved"] = Q
    for w in (0.3, 0.6):
        out[f"diffuseness: mix with uniform {w}"] = (1 - w) * P + w / K
    return out


def main():
    rng = np.random.default_rng(0); lines = []
    for label, conc in (("sharp (self-purity ~0.85)", 6.0), ("diffuse (self-purity ~0.55)", 0.8)):
        res = {}
        selfp = []
        for _ in range(REPS):
            P, m = draw(rng, N, K, conc)
            selfp.append(((P ** 2).sum(0) / P.sum(0)).mean())
            for name, Q in cases(rng, P, m, conc).items():
                Q = np.maximum(Q, 1e-12); Q = Q / Q.sum(1, keepdims=True)
                np_, cos, ratio, raw = score(P, Q)
                r = res.setdefault(name, {"k0": [], "min": [], "cos_min": [], "ratio_min": [], "raw_min": [], "forced": []})
                i = int(np.argmin(np_))
                r["k0"].append(np_[0]); r["min"].append(np_.min()); r["cos_min"].append(cos[i]); r["ratio_min"].append(ratio[i])
                r["raw_min"].append(raw.min()); r["forced"].append(int((np_ < 0.5).sum()))
        lines.append(f"== {label}: mean self-purity {np.mean(selfp):.2f}; {REPS} worlds, n {N}, K {K}")
        lines.append("   case | normalised purity of k0 | whole-solution min (cosine, norm ratio at the min) | raw purity min | communities < 0.5 | same solution (d <= 0.5)")
        for name, r in res.items():
            lines.append(f"   {name:34s} | {np.mean(r['k0']):.2f} | {np.mean(r['min']):.2f} ({np.mean(r['cos_min']):.2f}, {np.mean(r['ratio_min']):.2f})"
                         f" | {np.mean(r['raw_min']):.2f} | {np.mean(r['forced']):.2f} | {np.mean(np.array(r['min']) >= 0.5):.2f}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
