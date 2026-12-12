# RL-588: checks of the rearrangement used for the reconstructed side of beta (fit/stage2_closure.recon_kk):
#   sum_ij p_ik xhat_ij q_jl over the loss cells = [(P^T U_a) Z (Q^T U_b)^T]_kl minus hidden cells and the masked diagonal.
# (a) SymPy, symbolic, K 2, 2 x 3 entities (no masking); (b) random cases with hidden cells, a masked diagonal (same-facet
# relation), unobserved rows and row / column masks, against a brute-force dense sum; (c) one real stage-2 K-4 fit per
# approach, every relational matrix, brute force over the dense loss cells (parent x child: a random 3,000-row subset via
# rmask). Saved fits only.
import glob, json, sys, numpy as np, sympy as sp
from types import SimpleNamespace
from fit.stage2_closure import recon_kk
out = []
# (a) symbolic
K, na, nb = 2, 2, 3
Ua = sp.Matrix(na, K, lambda i, m: sp.Symbol(f"a{i}{m}")); Ub = sp.Matrix(nb, K, lambda j, n: sp.Symbol(f"b{j}{n}"))
Zs = sp.Matrix(K, K, lambda m, n: sp.Symbol(f"z{m}{n}"))
P = sp.Matrix(na, K, lambda i, k: sp.Symbol(f"p{i}{k}")); Q = sp.Matrix(nb, K, lambda j, l: sp.Symbol(f"q{j}{l}"))
Xh = Ua * Zs * Ub.T
lhs = sp.Matrix(K, K, lambda k, l: sum(P[i, k] * Xh[i, j] * Q[j, l] for i in range(na) for j in range(nb)))
rhs = (P.T * Ua) * Zs * (Q.T * Ub).T
out.append(f"(a) SymPy K 2, 2 x 3 entities: lhs - rhs simplifies to zero matrix: {sp.simplify(lhs - rhs) == sp.zeros(K, K)}")
# (b) random cases
rng = np.random.default_rng(588); worst = 0.0
def brute(U, Z, rd, Wa, Wb, rmask=None, cmask=None):
    a, b = rd.row_facet, rd.col_facet
    Xh = U[a] @ Z[rd.name] @ U[b].T
    M = np.zeros_like(Xh); rows = rd.obs_row_mask if rmask is None else rd.obs_row_mask & rmask
    cols = np.ones(Xh.shape[1], bool) if cmask is None else cmask
    M[np.ix_(rows, cols)] = 1.0
    M[rd.hid_row, rd.hid_col] = 0.0
    if rd.diag_masked: np.fill_diagonal(M, 0.0)
    return Wa.T @ (Xh * M) @ Wb
for case in range(300):
    same = case % 3 == 0; K = rng.integers(2, 6); n1 = rng.integers(5, 40); n2 = n1 if same else rng.integers(5, 40)
    U = {"A": rng.random((n1, K))}; U["B"] = U["A"] if same else rng.random((n2, K))
    Z = {"r": rng.random((K, K))}
    nh = rng.integers(0, 15); hr = rng.integers(0, n1, nh); hc = rng.integers(0, n2, nh)
    keep = np.unique(np.c_[hr, hc], axis=0); hr, hc = keep[:, 0], keep[:, 1]
    if same: k_ = hr != hc; hr, hc = hr[k_], hc[k_]
    rd = SimpleNamespace(row_facet="A", col_facet="A" if same else "B", name="r", obs_row_mask=rng.random(n1) < 0.8,
                         hid_row=hr, hid_col=hc, diag_masked=same)
    Wa = rng.dirichlet(np.ones(K), n1); Wb = Wa if same else rng.dirichlet(np.ones(K), n2)
    rm = rng.random(n1) < 0.7 if case % 2 else None; cm = rng.random(n2) < 0.7 if case % 4 == 1 else None
    R1 = recon_kk(U, Z, rd, Wa, Wb, rm, cm); R2 = brute(U, Z, rd, Wa, Wb, rm, cm)
    if np.abs(R2).max() > 0: worst = max(worst, np.abs(R1 - R2).max() / np.abs(R2).max())
    else: assert np.abs(R1).max() < 1e-12, 'zero reference but non-zero recon_kk'
out.append(f"(b) 300 random cases (K 2-5, hidden cells, masked diagonal, unobserved rows, row/column masks): largest relative difference {worst:.1e}")
# (c) real fits
from fit.aggregate import load_fit, _rds_of, load_UZ
from fit import measures as M
for ap in (2, 1):
    d = next(x for x in sorted(glob.glob("/mnt/hum01-rds/Basov/p91688di/m1_fits/stage2_K4/*"))
             if glob.glob(x + "/UZ.npz") and (lambda f: f["result"]["converged"] and int(f["job"]["K"]) == 4
                                              and int(f["job"]["approach"]) == ap)(load_fit(x)))
    f = load_fit(d); rds = _rds_of(f["job"]); U, Z = load_UZ(d)
    U = {k: np.asarray(v, float) for k, v in U.items()}; Z = {k: np.asarray(v, float) for k, v in Z.items()}
    rel = {x: tuple(v) for x, v in f["result"]["relations"].items()}
    P = {g: v["P"] for g, v in M.weighted_memberships(U, Z, rel).items()}
    for rd in rds:
        a, b = rd.row_facet, rd.col_facet
        rmask = None
        if U[a].shape[0] * U[b].shape[0] > 3e8:
            rmask = np.zeros(U[a].shape[0], bool); rmask[rng.choice(U[a].shape[0], 3000, replace=False)] = True
        R1 = recon_kk(U, Z, rd, P[a], P[b], rmask)
        rows = np.nonzero(rd.obs_row_mask if rmask is None else rd.obs_row_mask & rmask)[0]
        R2 = np.zeros_like(R1)
        hid = set(zip(rd.hid_row.tolist(), rd.hid_col.tolist()))
        for s in range(0, len(rows), 2000):
            rr = rows[s:s + 2000]; Xh = U[a][rr] @ Z[rd.name] @ U[b].T
            hm = np.isin(rd.hid_row, rr)
            for i, j in zip(rd.hid_row[hm], rd.hid_col[hm]):
                Xh[np.searchsorted(rr, i), j] = 0.0
            if rd.diag_masked:
                Xh[np.arange(len(rr)), rr] = 0.0
            R2 += P[a][rr].T @ Xh @ P[b]
        out.append(f"(c) approach {ap} {rd.name:20s} {U[a].shape[0]} x {U[b].shape[0]}"
                   f"{' (3,000-row subset)' if rmask is not None else ''}: hidden cells {len(rd.hid_row)}, "
                   f"diagonal masked {rd.diag_masked}; largest relative difference {np.abs(R1 - R2).max() / np.abs(R2).max():.1e}")
open("fit/results/stage2/check_recon_kk_rl588.log", "w").write("\n".join(out) + "\n"); print("\n".join(out))
