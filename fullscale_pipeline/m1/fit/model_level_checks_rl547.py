# RL-547 checks of the maths in RL-546 sections 2-3 and of "relative link strength" (SESSION_PROTOCOL §L 7a:
# numerical check on random numbers -> SymPy identity check).
import numpy as np, sympy as sp
rng = np.random.default_rng(547)
res = {}

# C1 (SymPy): det of the 3x3 core with Z_kl = 0 (symmetric part), and PSD <=> x^2/(ac) + y^2/(bc) <= 1
a, b, c, x, y = sp.symbols("a b c x y", positive=True)
Z = sp.Matrix([[a, 0, x], [0, b, y], [x, y, c]])
res["C1_det"] = sp.simplify(Z.det() - (a * b * c - a * y**2 - b * x**2)) == 0
# C1 (numerical): condition vs smallest eigenvalue on random cores
agree = 0; N = 200000
for _ in range(N):
    A, B, C = rng.uniform(0.1, 2, 3); X, Y = rng.uniform(0, 2, 2)
    cond = X**2 / (A * C) + Y**2 / (B * C) <= 1
    psd = np.linalg.eigvalsh(np.array([[A, 0, X], [0, B, Y], [X, Y, C]])).min() >= -1e-12
    agree += cond == psd
res["C1_numeric_agree"] = f"{agree}/{N}"

# C2 (SymPy): explicit non-negative S with S S^T = Z for the open configuration when c >= x^2/a + y^2/b
S = sp.Matrix([[sp.sqrt(a), 0, 0], [0, sp.sqrt(b), 0], [x / sp.sqrt(a), y / sp.sqrt(b), sp.sqrt(c - x**2 / a - y**2 / b)]])
res["C2_SST_equals_Z"] = sp.simplify(S * S.T - Z) == sp.zeros(3, 3)

# C3 (numerical): U Z U^T PSD <=> symmetric part of Z PSD, for random U of full column rank (U >= 0)
ok = 0; M = 3000
for _ in range(M):
    K = rng.integers(2, 6); n = 30
    U = rng.uniform(0, 1, (n, K)) * (rng.uniform(0, 1, (n, K)) < 0.5)
    U[:K] += np.eye(K)                                     # full column rank
    Zr = rng.uniform(0, 1, (K, K))
    zpsd = np.linalg.eigvalsh((Zr + Zr.T) / 2).min() >= -1e-10
    G = U @ Zr @ U.T; xpsd = np.linalg.eigvalsh((G + G.T) / 2).min() >= -1e-8
    ok += zpsd == xpsd
res["C3_numeric_agree"] = f"{ok}/{M}"

# C4 (SymPy): factor-analysis bound: det of correlation matrix = 0 at rho_kl = r1 r2 +- sqrt((1-r1^2)(1-r2^2))
r1, r2, r = sp.symbols("r1 r2 r", real=True)
R = sp.Matrix([[1, r, r1], [r, 1, r2], [r1, r2, 1]])
roots = sp.solve(sp.Eq(R.det(), 0), r)
res["C4_roots"] = [str(sp.simplify(q)) for q in roots]
res["C4_at_0.8"] = [float(q.subs({r1: 0.8, r2: 0.8})) for q in roots]

# C5 (SymPy): relative link strength under column rescaling
ck, cl, dk, dl = sp.symbols("c_k c_l d_k d_l", positive=True)
Zkk, Zll, Zkl, Zlk = sp.symbols("Z_kk Z_ll Z_kl Z_lk", positive=True)
# same-facet matrix: U -> U diag(c) needs Z -> diag(1/c) Z diag(1/c)
same = (Zkl / (ck * cl)) / sp.sqrt((Zkk / ck**2) * (Zll / cl**2))
res["C5_same_facet_invariant"] = sp.simplify(same - Zkl / sp.sqrt(Zkk * Zll)) == 0
# two-facet matrix: U -> U diag(c), V -> V diag(d) needs Z -> diag(1/c) Z diag(1/d)
two = (Zkl / (ck * dl)) / sp.sqrt((Zkk / (ck * dk)) * (Zll / (cl * dl)))
res["C5_two_facet_ratio_to_original"] = str(sp.simplify(two / (Zkl / sp.sqrt(Zkk * Zll))))
geo = sp.sqrt((Zkl / (ck * dl)) * (Zlk / (cl * dk)) / ((Zkk / (ck * dk)) * (Zll / (cl * dl))))
res["C5_two_facet_geometric_mean_invariant"] = sp.simplify(geo - sp.sqrt(Zkl * Zlk / (Zkk * Zll))) == 0

# C6 (numerical): reconstruction unchanged under the rescaling used in C5 (so the rescaling is a true symmetry)
U = rng.uniform(0, 1, (8, 3)); V = rng.uniform(0, 1, (7, 3)); Zr = rng.uniform(0, 1, (3, 3))
cc = rng.uniform(0.5, 2, 3); dd = rng.uniform(0.5, 2, 3)
res["C6_two_facet_symmetry"] = float(np.abs(U @ Zr @ V.T - (U * cc) @ (Zr / cc[:, None] / dd[None, :]) @ (V * dd).T).max())

for k, v in res.items():
    print(k, v)
