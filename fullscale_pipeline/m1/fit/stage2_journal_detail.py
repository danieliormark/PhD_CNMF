# Stage-2 part 3 detail (owner 2026-12-01: "yes, proceed with part 3"; RL-454): which journal-shaped communities the
# journal check found at the candidate K (same D1-M4 test and random streams as stage2_analysis.journal_counts), with
# journal, j_k, community size and the journal's articles' memberships. Reading only.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage2_journal_detail out.json
import os, sys, json
import numpy as np
from . import stage2_analysis as S, d1_extra as X
from .aggregate import load_fit

CELLS = ((1, 13, 0.3), (2, 9, 0.6), (2, 12, 0.6))
out = {}
dirs = [os.path.join(S.ROOT, "stage2"), os.path.join(S.ROOT, "stage1")]
for a, K, r in CELLS:
    rows = []
    for d in S._matching_dirs(dirs, a, K, "J2", r):
        f = load_fit(d)
        if not f["result"]["converged"]:
            continue
        j = f["job"]; rng = np.random.default_rng([a, K, j["group"], j["seed"], 107])
        t = X.text_fit(f, rng, n_art=10, n_child=10)
        if t["journal_shaped"]:
            for c in t["communities"]:
                rows.append({"group": j["group"], "seed": j["seed"], **{k: c[k] for k in ("k", "j_k", "journal_nlm", "journal_articles",
                             "size", "share_ge_0.3", "share_ge_0.5", "share_lt_0.1", "children_share_ge_0.5")},
                             "top_children": [" ".join(x["atoms"]) if isinstance(x["atoms"], list) else str(x["atoms"]) for x in c["top_children"]]})
    out[f"approach {a} K {K} r {r}"] = rows
    print(a, K, json.dumps(rows, ensure_ascii=False)[:1500])
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
