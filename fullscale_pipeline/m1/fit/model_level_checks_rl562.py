# RL-562 checks for plans/ticket107_layer2/proofs_and_checks.md (seconds, no fits):
# (1) S2: directional derivative of the child word-similarity contrast term (fit/terms.py) along "scale child i's raw row
#     by c" — non-zero only through the differentiable column L2 norms (U_norm = U / ||U[:,k]||); zero with norms detached.
# (2) R11: a non-negative orthogonal matrix is a permutation matrix — SymPy for K = 2, numerical search for K = 3, 4.
# Run from fullscale_pipeline/m1:  python -m fit.model_level_checks_rl562
import numpy as np
import scipy.sparse as sp
import sympy
import torch

from .terms import WordSimilarityContrast


def child_coupling():
    torch.manual_seed(0)
    K, n_child, n_art = 4, 300, 200
    U = {"child": torch.rand(n_child, K, dtype=torch.float64) ** 3, "article": torch.rand(n_art, K, dtype=torch.float64) ** 3}
    Z = {"child_article": torch.diag(torch.rand(K, dtype=torch.float64) + 0.5)}
    rels = {"child_article": ("child", "article")}
    W = sp.random(n_child, n_child, density=0.02, random_state=0)
    W = ((W + W.T) > 0).astype(float)
    W.setdiag(0)
    term = WordSimilarityContrast("child", W)

    def val(Uc, detach):
        UU = dict(U, child=Uc)
        s = {f: (UU[f].norm(dim=0).detach() if detach else UU[f].norm(dim=0)) for f in UU}
        Un = {f: UU[f] / s[f] for f in UU}
        Zs = {r: Z[r] * torch.outer(s[a], s[b]) for r, (a, b) in rels.items()}
        return term.value(Un, Zs, rels)

    for detach in (False, True):
        Uc = U["child"].clone().requires_grad_(True)
        g, = torch.autograd.grad(val(Uc, detach), Uc)
        d = (g * Uc.detach()).sum(1).abs()
        print(f"  column norms {'detached' if detach else 'differentiable (as in the fit)'}: |row-scaling derivative| "
              f"median {d.median():.2e}, max {d.max():.2e}; |gradient row| median {g.norm(dim=1).median():.2e}")


def nonneg_orthogonal():
    t = sympy.symbols("t", real=True)
    for name, Q in (("rotation", sympy.Matrix([[sympy.cos(t), -sympy.sin(t)], [sympy.sin(t), sympy.cos(t)]])),
                    ("reflection", sympy.Matrix([[sympy.cos(t), sympy.sin(t)], [sympy.sin(t), -sympy.cos(t)]]))):
        sols = [s for s in sympy.solveset(sympy.sin(t), t, sympy.Interval(0, 2 * sympy.pi, False, True))
                if all(sympy.simplify(e.subs(t, s)) >= 0 for e in Q)]
        sols += [s for s in sympy.solveset(sympy.cos(t), t, sympy.Interval(0, 2 * sympy.pi, False, True))
                 if all(sympy.simplify(e.subs(t, s)) >= 0 for e in Q)]
        print(f"  K = 2 {name}: angles with all cells >= 0: {sorted(set(sols))} -> {[Q.subs(t, s).tolist() for s in sorted(set(sols))]}")
    rng = np.random.default_rng(0)
    for K in (3, 4):
        best = -np.inf
        for _ in range(200000):
            Q, _ = np.linalg.qr(rng.normal(size=(K, K)))
            best = max(best, Q.min())
        print(f"  K = {K}: 200,000 random orthogonal matrices, largest smallest cell {best:.3f} (< 0: none non-negative)")


if __name__ == "__main__":
    print("(1) child word-similarity term vs row rescaling (S2)")
    child_coupling()
    print("(2) non-negative orthogonal matrices (R11)")
    nonneg_orthogonal()
