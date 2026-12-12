# RL-603: does the W2 world generator destroy structure on the semantic side (child×article, parent×child)? Companion of
# RL-597 / RL-601 (owner 2026-12-12: "Please launch the check"). Real = one real pipeline-stage-2 K-4 fit's ties
# (visible + hidden; the semantic matrices are the same in both approaches); worlds = W2 (real tie counts, real values)
# worlds 1-3 of the yardstick's world-type step for each approach, regenerated. Saved data only, binary ties.
# Measures (direct analogues of RL-601's):
#   T_art   transitivity of the article×article projection of child×article (articles tied if they share a child)
#   rep     share of article pairs sharing >=1 child that share >=2 children
#   cross   share of child pairs sharing a parent that also share an article (dependency BETWEEN parent×child and
#           child×article; analogue of "co-author pairs who also share an organisation")
#   cross_r share of child pairs sharing an article that also share a parent (the same overlap from the other side)
import glob, json, sys, numpy as np, scipy.sparse as sp
from multiprocessing import Pool
from fit.aggregate import load_fit, _rds_of

def B(rd):
    r = np.concatenate([rd.tie_row, rd.hid_tie_row]); c = np.concatenate([rd.tie_col, rd.hid_tie_col])
    M = sp.coo_matrix((np.ones(len(r)), (r, c)), shape=rd.shape).tocsr(); M.data[:] = 1.0; return M

def measures(rds):
    R = {x.name: x for x in rds}
    CA = B(R["child_article"])            # article × child
    PC = B(R["parent_child"])             # parent × child
    Aa = (CA @ CA.T).toarray().astype(np.float32); np.fill_diagonal(Aa, 0)
    shared = Aa[np.triu_indices_from(Aa, 1)]; n_pairs = int((shared > 0).sum()); rep = float((shared >= 2).sum() / n_pairs)
    A = (Aa > 0).astype(np.float32); deg = A.sum(1); tri = float(np.einsum("ij,ij->", A @ A, A)) / 6
    T_art = 3 * tri / float((deg * (deg - 1) / 2).sum())
    Cp = sp.triu((PC.T @ PC).tocsr(), 1).tocsr(); Cp.data[:] = 1.0
    Ca = sp.triu((CA.T @ CA).tocsr(), 1).tocsr(); Ca.data[:] = 1.0
    both = Cp.multiply(Ca).nnz
    return {"T_art": T_art, "rep": rep, "cross": both / Cp.nnz, "cross_r": both / Ca.nnz,
            "art_pairs": n_pairs, "child_pairs_par": int(Cp.nnz), "child_pairs_art": int(Ca.nnz)}

def run(task):
    name, ap, ws = task
    if ws == 0:
        d = next(x for x in sorted(glob.glob("/mnt/hum01-rds/Basov/p91688di/m1_fits/stage2_K4/*"))
                 if int(load_fit(x)["job"]["approach"]) == ap and int(load_fit(x)["job"]["K"]) == 4)
        return name, measures(_rds_of(load_fit(d)["job"]))
    from fit.planted_offdiag import make_world
    jobs = [json.loads(l) for l in open("fit/slurm/jobs_degree_worlds_s1.jsonl")]
    j = next(j for j in jobs if j["approach"] == ap and j["world"]["values"] == "real" and j["world"]["world_seed"] == ws)
    rds, *_ = make_world(j["world"]); return name, measures(rds)

if __name__ == "__main__":
    tasks = [("real", 1, 0)] + [(f"W2 a{ap} w{ws}", ap, ws) for ap in (1, 2) for ws in (1, 2, 3)]
    with Pool(len(tasks)) as p:
        rows = p.map(run, tasks, chunksize=1)
    keys = ["T_art", "rep", "cross", "cross_r", "art_pairs", "child_pairs_par", "child_pairs_art"]
    print("source     " + "  ".join(f"{k:>15s}" for k in keys))
    for n, m in rows:
        print(f"{n:10s} " + "  ".join(f"{m[k]:15.3f}" if isinstance(m[k], float) else f"{m[k]:15d}" for k in keys))
