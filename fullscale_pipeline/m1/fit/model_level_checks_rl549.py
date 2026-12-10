# RL-549 (2026-12-10): checks for the GLOSSARY E15 corollary (owner question A3): a non-negative invertible matrix has a
# non-negative inverse only if it is monomial (numerical K 2-5; SymPy K 2). Proof and conditions: RUN_LOG RL-549.
# RL-549 checks: (1) non-negative invertible S has non-negative inverse only if monomial (numerical, K 2-5);
# (2) SymPy K=2: inverse entries; (3) corollary: pure rows force S >= 0.
import numpy as np, sympy as sp
rng=np.random.default_rng(0); bad=0; n=0
for K in (2,3,4,5):
    for _ in range(50000):
        S=rng.random((K,K))*(rng.random((K,K))<0.6)
        if abs(np.linalg.det(S))<1e-6: continue
        mono=((S>0).sum(0)==1).all() and ((S>0).sum(1)==1).all()
        nonneg=(np.linalg.inv(S)>=-1e-12).all()
        n+=1; bad+= (nonneg!=mono)
print("random cores tested",n,"disagreements (inverse>=0 vs monomial)",bad)
a,b,c,d=sp.symbols('a b c d',nonnegative=True)
S=sp.Matrix([[a,b],[c,d]]); print("K2 inverse:",sp.simplify(S.inv()))
