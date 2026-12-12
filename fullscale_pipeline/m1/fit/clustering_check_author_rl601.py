# RL-601: does the W2 world generator also destroy structure in the author-facet approach (approach 1)? Companion of RL-597
# (article×article transitivity real 0.768 vs W2 0.045). Real = one real pipeline-stage-2 K-4 approach-1 fit's ties
# (visible + hidden); worlds = W2 (real tie counts, real values) worlds 1-5 of the yardstick's world-type step, regenerated.
# Saved data only, binary ties. Measures (all on the author-side matrices X_author_article, X_author_affiliation):
#   T_art   transitivity of the article×article projection of author_article (articles tied if they share an author;
#           the direct analogue of RL-597)
#   T_auth  transitivity of the author×author projection of author_article (co-authorship)
#   rep     share of co-author pairs (>=1 shared article) who share >=2 articles (repeat co-authorship)
#   T_org   transitivity of the author×author projection of author_affiliation (authors tied if they share an organisation)
#   cross   share of co-author pairs who also share an organisation (dependency BETWEEN the two matrices)
# transitivity = 3 x triangles / connected triples (global clustering coefficient).
import glob, json, numpy as np, scipy.sparse as sp
from fit.aggregate import load_fit, _rds_of
from fit.planted_offdiag import make_world

def B(rd):
    r = np.concatenate([rd.tie_row, rd.hid_tie_row]); c = np.concatenate([rd.tie_col, rd.hid_tie_col])
    M = sp.coo_matrix((np.ones(len(r)), (r, c)), shape=rd.shape).tocsr(); M.data[:] = 1.0; return M

def proj(M):  # one-mode projection on rows: counts of shared columns, diagonal removed
    P = (M @ M.T).tocsr(); P.setdiag(0); P.eliminate_zeros(); return P

def trans(P):
    A = P.copy(); A.data[:] = 1.0
    deg = np.asarray(A.sum(1)).ravel(); tri = (A @ A).multiply(A).sum() / 6
    return 3 * tri / (deg * (deg - 1) / 2).sum()

def measures(rds):
    R = {x.name: x for x in rds}
    AA = B(R["author_article"]); AO = B(R["author_affiliation"])
    Pa = proj(AA); Po = proj(AO)
    co = sp.triu(Pa, 1).tocsr(); n_co = co.nnz
    rep = (co.data >= 2).sum() / n_co
    Pob = Po.copy(); Pob.data[:] = 1.0
    cross = sp.triu(co.multiply(Pob), 1).nnz / n_co
    return {"T_art": trans(proj(AA.T.tocsr())), "T_auth": trans(Pa), "rep": rep, "T_org": trans(Po), "cross": cross,
            "co_pairs": n_co}

d = next(x for x in sorted(glob.glob("/mnt/hum01-rds/Basov/p91688di/m1_fits/stage2_K4/*"))
         if int(load_fit(x)["job"]["approach"]) == 1 and int(load_fit(x)["job"]["K"]) == 4)
rows = [("real", measures(_rds_of(load_fit(d)["job"])))]
jobs = [json.loads(l) for l in open("fit/slurm/jobs_degree_worlds_s1.jsonl")]
for ws in range(1, 6):
    j = next(j for j in jobs if j["approach"] == 1 and j["world"]["values"] == "real" and j["world"]["world_seed"] == ws)
    rds, *_ = make_world(j["world"]); rows.append((f"W2 w{ws}", measures(rds)))
keys = ["T_art", "T_auth", "rep", "T_org", "cross", "co_pairs"]
print("source  " + "  ".join(f"{k:>8s}" for k in keys))
for n, m in rows:
    print(f"{n:7s} " + "  ".join(f"{m[k]:8.3f}" if k != "co_pairs" else f"{m[k]:8d}" for k in keys))
