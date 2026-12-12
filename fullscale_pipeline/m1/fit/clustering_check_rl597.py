# RL-597: transitivity (global clustering coefficient, binary, undirected) of article×article — one real pipeline-stage-2 K-4 fit's
# visible ties vs W2 world 1 of the seesaw yardstick's world-type step (regenerated). Saved data only.
import glob, json, numpy as np, scipy.sparse as sp
from fit.aggregate import load_fit, _rds_of
from fit.planted_offdiag import make_world
def trans(rd, n):
    r, c = rd.tie_row, rd.tie_col
    A = sp.coo_matrix((np.ones(len(r)), (r, c)), shape=(n, n)).tocsr(); A = ((A + A.T) > 0).astype(float); A.setdiag(0); A.eliminate_zeros()
    deg = np.asarray(A.sum(1)).ravel(); tri = (A @ A).multiply(A).sum() / 6
    triples = (deg * (deg - 1) / 2).sum()
    return 3 * tri / triples, int(tri), int(A.nnz // 2)
d = next(x for x in sorted(glob.glob("/mnt/hum01-rds/Basov/p91688di/m1_fits/stage2_K4/*")) if (lambda f: int(f["job"]["approach"]) == 2 and int(f["job"]["K"]) == 4)(load_fit(x)))
rd = [x for x in _rds_of(load_fit(d)["job"]) if x.name == "article_article"][0]
print("real   article_article transitivity %.3f triangles %d ties %d" % trans(rd, 2136))
jobs = [json.loads(l) for l in open("fit/slurm/jobs_degree_worlds_s1.jsonl")]
for vt in ("real",):
    j = next(j for j in jobs if j["approach"] == 2 and j["world"]["values"] == vt and j["world"]["world_seed"] == 1)
    rds, *_ = make_world(j["world"])
    rdw = [x for x in rds if x.name == "article_article"][0]
    print("W2 w1  article_article transitivity %.3f triangles %d ties %d" % trans(rdw, 2136))
