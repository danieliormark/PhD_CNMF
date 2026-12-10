# Model-level check for the owner's point 2.1 (RL-546; owner: "yes, go ahead with 2.1 at the model level"). Noise-free constructed worlds, K 3: communities k=0, l=1, m=2,
# n entities per community per facet, pure in the truth (loading 1 on their own community), plus (argument 2) MIXED
# entities per community pair with loadings 0.5 / 0.5 (0 = pure truth; 5 = mixed truth).
# Usage: python -m fit.model_level_joint_links fit/results/model_level/joint_links_pure.json 0   (… _mixed.json 5)
# Note: the mixed-truth two-facet closed configuration at rho 0.6 in joint_links_mixed.json is a poor local solution
# (loss 0.297); refitted with 3 x 8 starts: loss 0.150, seesaw 0.184 for all three pairs (RL-546).
# Exp 1: one matrix with the same factor matrix on both sides (like article x article; diagonal masked):
#        X = U Z U^T. Fit with a diagonal core only (RL-549 correction: no free-core fit is run); report the residual.
# Exp 2: leakage. Design S: X1 = A x A (same factor matrix both sides, diagonal masked; link configuration planted),
#        X2 = A x C (diagonal). Design B: X1 = A x B (links), X2 = A x C, X3 = B x D (diagonal).
#        Fit with diagonal cores (= links absorbed). Per pair {k,l}: beta_r = (R[k,l]+R[l,k]) / (D[k,l]+D[l,k]), with
#        D over non-zero data cells, R over all loss cells, membership shares p_ik ~ U_ik/||U_:k|| * w_k (w_k = summed
#        diagonal of the column-scaled cores of the facet's matrices, normalised), columns matched to the truth by
#        Hungarian assignment on cosine. Seesaw s(X1 -> X2) = min(1 - beta_X1, beta_X2 - 1).
import itertools, json, sys
import numpy as np, torch
from scipy.optimize import linear_sum_assignment
torch.set_num_threads(1)
K, n = 3, 20
LABEL = {0: "k", 1: "l", 2: "m"}
PAIRS = [(0, 1), (0, 2), (1, 2)]


def Zconf(conf, rho):
    Z = np.eye(K)
    for a, b in {"none": [], "km": [(0, 2)], "km+lm": [(0, 2), (1, 2)], "triangle": [(0, 2), (1, 2), (0, 1)]}[conf]:
        Z[a, b] = Z[b, a] = rho
    return Z


MIXED = int(sys.argv[2]) if len(sys.argv) > 2 else 0   # mixed entities per community pair (0.5 / 0.5)
MIN_TIES = 10


def pure(mixed=None):
    mixed = MIXED if mixed is None else mixed
    U = np.zeros((K * n + 3 * mixed, K))
    for c in range(K):
        U[c * n:(c + 1) * n, c] = 1
    for i, (a, b) in enumerate(PAIRS):
        U[K * n + i * mixed: K * n + (i + 1) * mixed, [a, b]] = 0.5
    return U


def fit(rels, facets, diag_core=True, starts=6, epochs=5000, seed=0):
    """rels: list of (name, row facet, col facet, X, mask). Returns best (loss, U dict, Z dict)."""
    best = None
    for s in range(starts):
        g = torch.Generator().manual_seed(seed * 100 + s)
        U = {f: torch.rand(facets[f], K, generator=g, dtype=torch.float64).requires_grad_() for f in facets}
        Z = {nm: (torch.rand(K, generator=g, dtype=torch.float64) if diag_core else
                  torch.rand(K, K, generator=g, dtype=torch.float64)).requires_grad_() for nm, *_ in rels}
        opt = torch.optim.Adam(list(U.values()) + list(Z.values()), lr=0.02)
        T = [(nm, a, b, torch.tensor(X), torch.tensor(M)) for nm, a, b, X, M in rels]
        for e in range(epochs):
            opt.zero_grad()
            L = 0
            for nm, a, b, X, M in T:
                Zm = torch.diag(Z[nm]) if diag_core else Z[nm]
                L = L + (((U[a] @ Zm @ U[b].T - X) * M) ** 2).sum()
            L.backward(); opt.step()
            with torch.no_grad():
                for t in list(U.values()) + list(Z.values()):
                    t.clamp_(min=0)
        if best is None or L.item() < best[0]:
            best = (L.item(), {f: U[f].detach().numpy().copy() for f in U},
                    {nm: (np.diag(Z[nm].detach().numpy()) if diag_core else Z[nm].detach().numpy()).copy() for nm in Z})
    return best


def exp1():
    out = []
    U = pure(0); M = 1 - np.eye(K * n)
    for conf, rho in [("km", 0.8), ("km+lm", 0.3), ("km+lm", 0.6), ("km+lm", 0.8), ("triangle", 0.8)]:
        Z = Zconf(conf, rho); X = U @ Z @ U.T
        nrm = np.sqrt(((X * M) ** 2).sum()); X = X / nrm
        ev = np.linalg.eigvalsh(Z).min()
        rel = [("X", "A", "A", X, M)]
        Ld, *_ = fit(rel, {"A": K * n}, True)
        out.append(dict(conf=conf, rho=rho, min_eig_Z=round(float(ev), 3), resid_diag=Ld))
        print(out[-1], flush=True)
    return out


def shares(U, Zs_list):
    nrm = np.linalg.norm(U, axis=0) + 1e-12
    w = sum(np.diag(Zs) for Zs in Zs_list); w = w / w.sum()
    P = U / nrm * w
    return P / (P.sum(1, keepdims=True) + 1e-12)


def match(U):
    T = pure(); C = (U / (np.linalg.norm(U, axis=0) + 1e-12)).T @ (T / np.linalg.norm(T, axis=0))
    r, c = linear_sum_assignment(-C)
    m = np.empty(K, int); m[r] = c
    return m   # fitted column r -> true community m[r]


def betas(rels, U, Z):
    facets = {}
    for nm, a, b, X, M in rels:
        Zs = np.linalg.norm(U[a], axis=0)[:, None] * Z[nm] * np.linalg.norm(U[b], axis=0)[None, :]
        facets.setdefault(a, []).append(Zs); facets.setdefault(b, []).append(Zs)
    P, mp = {}, {}
    for f in facets:
        P[f] = shares(U[f], facets[f]); mp[f] = match(U[f])
    out = {}
    for nm, a, b, X, M in rels:
        Pa = np.zeros_like(P[a]); Pa[:, mp[a]] = P[a]
        Pb = np.zeros_like(P[b]); Pb[:, mp[b]] = P[b]
        Xh = U[a] @ Z[nm] @ U[b].T
        D = Pa.T @ (X * M * (X > 0)) @ Pb
        C = Pa.T @ ((X * M) > 0).astype(float) @ Pb
        R = Pa.T @ (Xh * M) @ Pb
        out[nm] = {f"{LABEL[k]}{LABEL[l]}": float((R[k, l] + R[l, k]) / (D[k, l] + D[l, k]))
                   if C[k, l] + C[l, k] >= MIN_TIES else None for k, l in PAIRS}
        out[nm]["profiles_" + a] = [np.round(Pa[c * n:(c + 1) * n].mean(0), 3).tolist() for c in range(K)]
    return out


def exp2():
    out = []
    U = pure(); N = len(U); Mfull = np.ones((N, N)); Mmask = 1 - np.eye(N)
    for design in ("S", "B"):
        for conf in ("none", "km", "km+lm", "triangle"):
            for rho in (0.3, 0.6):
                if conf == "none" and rho == 0.6:
                    continue
                Z = Zconf(conf, rho)
                if design == "S":
                    X1 = U @ Z @ U.T; M1 = Mmask
                    rels = [("X1", "A", "A", X1, M1), ("X2", "A", "C", U @ U.T, Mfull)]
                    fac = {"A": N, "C": N}
                else:
                    rels = [("X1", "A", "B", U @ Z @ U.T, Mfull), ("X2", "A", "C", U @ U.T, Mfull),
                            ("X3", "B", "D", U @ U.T, Mfull)]
                    fac = {f: N for f in "ABCD"}
                rels = [(nm, a, b, X / np.sqrt(((X * M) ** 2).sum()), M) for nm, a, b, X, M in rels]
                L, Uf, Zf = fit(rels, fac, True)
                B = betas(rels, Uf, Zf)
                s = {p: (min(1 - B["X1"][p], B["X2"][p] - 1) if B["X1"][p] is not None and B["X2"][p] is not None
                         else None) for p in ("kl", "km", "lm")}
                rec = dict(design=design, conf=conf, rho=rho, loss=L, beta=B, seesaw_X1_to_X2=s)
                if design == "B":
                    rec["seesaw_X1_to_X3"] = {p: (min(1 - B["X1"][p], B["X3"][p] - 1)
                                                  if B["X1"][p] is not None and B["X3"][p] is not None else None)
                                              for p in ("kl", "km", "lm")}
                out.append(rec)
                print(json.dumps({k: v for k, v in rec.items() if k != "beta"}),
                      {nm: {p: (round(B[nm][p], 3) if B[nm][p] is not None else None) for p in ("kl", "km", "lm")}
                       for nm in B}, flush=True)
    return out


if __name__ == "__main__":
    res = {"exp1": exp1() if MIXED == 0 else None, "exp2": exp2()}
    json.dump(res, open(sys.argv[1], "w"), indent=1)
