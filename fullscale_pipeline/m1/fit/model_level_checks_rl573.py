# RL-573 (2026-12-11): numerical check of the scope question for "set of between-community links in core tensor Z".
# Claim: facet A enters two-facet matrices X1 = U_A Z1 U_B^T and X2 = U_A Z2 U_C^T. Changing only A's memberships,
# U_A' = U_A S, gives cores Z1' = S^-1 Z1 and Z2' = S^-1 Z2 (same X1, X2). Both become diagonal iff Z2 = Z1 E, E diagonal
# (the same links, columns rescaled), with S = Z1 D^-1 >= 0 (so U_A S >= 0 even with pure A-entities). If Z2's links
# differ (e.g. Z2 diagonal), no such S exists: the links cannot be absorbed into A in both matrices at once.
import numpy as np

rng = np.random.default_rng(573)
K = 3
UA = np.vstack([np.eye(K)] * 5 + [rng.dirichlet(np.ones(K), 10)])        # pure and mixed A-entities
UB, UC = rng.random((20, K)), rng.random((20, K))
Z1 = np.diag([1.0, 0.8, 1.2]); Z1[0, 1] = Z1[1, 0] = 0.3                 # link {0,1}
out = {}
for name, Z2 in (("same links (Z2 = Z1 E)", Z1 @ np.diag([0.5, 2.0, 1.0])), ("different links (Z2 diagonal)", np.diag([0.7, 1.1, 0.9]))):
    D = np.eye(K)                                                        # target diagonal of Z1'
    S = Z1 @ np.linalg.inv(D)                                            # makes Z1' = D diagonal
    Si = np.linalg.inv(S)
    Z1p, Z2p, UAp = Si @ Z1, Si @ Z2, UA @ S
    off = lambda Z: float(np.abs(Z - np.diag(np.diag(Z))).max())
    out[name] = {"Z1' off-diagonal max": off(Z1p), "Z2' off-diagonal max": off(Z2p),
                 "U_A S min": float(UAp.min()), "Z2' min": float(Z2p.min()),
                 "X1 max |diff|": float(np.abs(UA @ Z1 @ UB.T - UAp @ Z1p @ UB.T).max()),
                 "X2 max |diff|": float(np.abs(UA @ Z2 @ UC.T - UAp @ Z2p @ UC.T).max())}
for k, v in out.items():
    print(k, {a: round(b, 12) for a, b in v.items()})
