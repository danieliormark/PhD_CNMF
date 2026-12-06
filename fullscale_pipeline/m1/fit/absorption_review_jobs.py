# Fits for the external review of the community-link absorption reading (ticket 107; review = repository-root file
# "triangulation on community link absorption", commit ebf1dad; assessment RL-510; owner 2026-12-06: "I approve tests a-f
# as well as g-h. If csf is needed let me know"). Job lists only; the fits run on CSF3 (owner submits). RL-511.
#
# (g) More planted worlds (stage planted_offdiag, so the existing readings pick them up; same settings as RL-485/486):
#     fitted truth, production start, density x 1, production lambda_child:
#       no-link worlds 6-50 (45 fits; with 1-5: 50 worlds) -> per-relation-pair and family-wise no-link thresholds;
#       community links in each of the five relations at rho 0.1 / 0.3 / 0.6, worlds 6-20 (225 fits; with 1-5: 20 worlds
#       per cell) -> planted detection rates with usable intervals.
#     synthetic truth, production start, density x 1, lambda_child 0: no-link worlds 6-20 (15 fits; 20 worlds).
#     World seeds 11-50 take their truth from the other seeds of the stage-2 groups (planted_offdiag.truth_fit_dir).
# (h) Optimisation checks of the diagonal cores:
#     h1 real data, K 4, both approaches, the stage-2 production settings of each fit copied from its spec.json:
#        "random"  : random start (uniform factor and core matrices, fit.init.random_start) — every core cell non-zero;
#        "offdiag50": production start with off-diagonal core cells at 50 % of the diagonal (production: 10 %);
#        2 seeds per hold-out group (the two lowest seeds of the stage-2 cell, so paired with existing production fits);
#        "diagonal": production start, every core held diagonal (solver diagonal_cores="all"), lowest seed per group.
#        2 approaches x 10 groups x (2 + 2 + 1) = 100 fits, stage core_start_K4.
#     h2 planted, fitted truth, production start, density x 1, every core held diagonal: carriers child x article and
#        article x article at rho 0.3 / 0.6, plus the no-link world, worlds 1-5 (25 fits), stage planted_offdiag_diag
#        (own stage, so the planted readings of the production arm do not mix them in).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.absorption_review_jobs --out fit/slurm/jobs_absorption_review.jsonl
import argparse, json, os

os.environ.setdefault("M1_ALIGNED", "1")
from .planted_offdiag import BASE_JOB, LAMBDA_CHILD

CARRIERS = ("parent_child", "child_article", "article_affiliation", "article_article", "article_journal")


def planted_job(truth, ws, link_relation, rho, stage="planted_offdiag", diagonal=False):
    j = dict(BASE_JOB, seed=ws, stage=stage, terms=dict(LAMBDA_CHILD) if truth == "fitted" else {},
             world={"truth": truth, "world_seed": ws, "link_relation": link_relation, "rho": rho,
                    "density": 1.0, "K": 4, "start": "production"})
    if truth == "synthetic":
        j["arm"] = dict(j["arm"], r=0.0)
    if diagonal:
        j["diagonal_cores"] = "all"
    return j


def jobs_g():
    out = [planted_job("fitted", ws, "none", 0.0) for ws in range(6, 51)]
    out += [planted_job("fitted", ws, lr, rho) for ws in range(6, 21) for lr in CARRIERS for rho in (0.1, 0.3, 0.6)]
    out += [planted_job("synthetic", ws, "none", 0.0) for ws in range(6, 21)]
    return out


def jobs_h2():
    out = [planted_job("fitted", ws, "none", 0.0, stage="planted_offdiag_diag", diagonal=True) for ws in range(1, 6)]
    out += [planted_job("fitted", ws, lr, rho, stage="planted_offdiag_diag", diagonal=True)
            for ws in range(1, 6) for lr in ("child_article", "article_article") for rho in (0.3, 0.6)]
    return out


def jobs_h1():
    from .stage2_readings import stage2_cells
    out = []
    for a, K, r, g, dirs in stage2_cells({1: (4,), 2: (4,)}):
        specs = sorted((json.load(open(d + "/spec.json"))["job"] for d in dirs), key=lambda j: j["seed"])
        for rank, base in enumerate(specs[:2]):
            base = {k: v for k, v in base.items()}
            base["stage"] = "core_start_K4"
            rnd = {k: v for k, v in base.items() if k not in ("social_link_start", "random_links", "offdiag_level",
                                                               "offdiag_semantic")}
            rnd["start"] = "random"
            out.append(rnd)
            out.append(dict(base, offdiag_level=0.5))
            if rank == 0:
                out.append(dict(base, diagonal_cores="all"))
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    g, h1, h2 = jobs_g(), jobs_h1(), jobs_h2()
    js = h1 + h2 + g                                   # real-data checks first (longest expected: random starts)
    with open(a.out, "w") as fh:
        for j in js:
            fh.write(json.dumps(j, sort_keys=True) + "\n")
    print(f"{len(js)} jobs -> {a.out}  (g {len(g)}, h1 {len(h1)}, h2 {len(h2)})")


if __name__ == "__main__":
    main()
