# Planted mixed entities ("planted bridges", proposal 3; ticket 107, RL-516; owner 2026-12-07: "I think now we can move
# towards proposal 3 Please prepare the csf code"). Job list only; the fits run on CSF3 (owner submits).
#
# Question: when a fitted entity has loadings spread over two latent dimensions (communities), is it a genuine bridge, or a
# nearly single-dimension entity made to look mixed because it absorbed tie weight that a community link (off-diagonal core
# cell) would otherwise carry? RL-512 found both readings near-equivalent in loss for article x article.
#
# Worlds (fit/planted_offdiag.make_world, spec key "bridges"): fitted truth (aligned stage-2 approach-2 K-4 fit of the
# world seed's hold-out group, cores diagonal), Poisson ties at the trial's tie counts, production start, density x 1,
# production lambda_child, K 4. Before ties are drawn, 10 % (at least 20) of one facet's entities whose weighted membership
# share on their main dimension is >= 0.9 and whose tie count is >= 2 get loadings split: share 1 - m on the main
# dimension, m on its partner (dimension pairs {0,1}, {2,3}, as the planted links), total weighted loading unchanged.
#   Arm A, bridges alone: facet article / child / organisation / journal x m 0.25 / 0.5 x world seeds 1-10 (80 fits).
#   Arm B, bridges plus a community link: article bridges x m 0.25 / 0.5 plus an article x article community link at
#     rho 0.3 on the same dimension pairs, world seeds 1-10 (20 fits).
# References without new fits (same truths, no bridges): stage planted_offdiag, fitted-truth no-link worlds 1-10 (pure
# baseline of the same entities) and link worlds per carrier at rho 0.1 / 0.3 / 0.6 (false mixing of pure entities).
# Note: child bridges are planted without regard to word similarity, so lambda_child (production setting) works against them.
#
# Approach-1 arm (owner 2026-12-07: "I approve the approach-1 arm, please build it"; RL-517 proposal, RL-518 build), stage
# planted_bridges_a1, world spec "approach": 1 (truths: stage-2 approach-1 K-4 fits; approach-1 production settings, which
# differ from approach 2 only in lambda_child 702.80 = r 0.3 x basis 2342.6778):
#   no-link worlds 1-10 (10; references, none existed for approach 1); author bridges x m 0.25 / 0.5 x worlds 1-10 (20);
#   organisation bridges (single-relation facet in approach 1: author x affiliation) x m x worlds 1-10 (20); an author x
#   article community link at rho 0.3, no bridges, worlds 1-10 (10). 60 fits. Optional (not approved separately):
#   --with-affiliation-link adds an author x affiliation link at rho 0.3, worlds 1-10 (10).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.planted_bridges_jobs --out fit/slurm/jobs_planted_bridges.jsonl
#        approach-1 arm: ... --arm a1 --out fit/slurm/jobs_planted_bridges_a1.jsonl
import argparse, json, os

os.environ.setdefault("M1_ALIGNED", "1")
from .planted_offdiag import BASE_JOB, LAMBDA_CHILD

STAGE = "planted_bridges"
FACETS = ("article", "child", "organisation", "journal")
SHARES = (0.25, 0.5)
WORLDS = tuple(range(1, 11))


def bridge_job(ws, facet, share, link_relation="none", rho=0.0):
    return dict(BASE_JOB, seed=ws, stage=STAGE, terms=dict(LAMBDA_CHILD),
                world={"truth": "fitted", "world_seed": ws, "link_relation": link_relation, "rho": rho, "density": 1.0,
                       "K": 4, "start": "production",
                       "bridges": {"facet": facet, "share": share, "fraction": 0.1, "min_main": 0.9, "min_degree": 2,
                                   "min_count": 20}})


def jobs():
    a = [bridge_job(ws, f, m) for f in FACETS for m in SHARES for ws in WORLDS]
    b = [bridge_job(ws, "article", m, "article_article", 0.3) for m in SHARES for ws in WORLDS]
    return a, b


STAGE_A1 = "planted_bridges_a1"
BASE_JOB_A1 = dict(BASE_JOB, approach=1, arm=dict(BASE_JOB["arm"], basis=2342.6778))      # stage2_K4 approach-1 spec.json
LAMBDA_CHILD_A1 = {"lambda_child": 702.8033309433991, "w_form": "contrast"}


def a1_job(ws, facet=None, share=None, link_relation="none", rho=0.0):
    w = {"truth": "fitted", "world_seed": ws, "link_relation": link_relation, "rho": rho, "density": 1.0, "K": 4,
         "start": "production", "approach": 1}
    if facet:
        w["bridges"] = {"facet": facet, "share": share, "fraction": 0.1, "min_main": 0.9, "min_degree": 2, "min_count": 20}
    return dict(BASE_JOB_A1, seed=ws, stage=STAGE_A1, terms=dict(LAMBDA_CHILD_A1), world=w)


def jobs_a1(with_affiliation_link=False):
    out = [a1_job(ws) for ws in WORLDS]
    out += [a1_job(ws, f, m) for f in ("author", "organisation") for m in SHARES for ws in WORLDS]
    out += [a1_job(ws, link_relation="author_article", rho=0.3) for ws in WORLDS]
    if with_affiliation_link:
        out += [a1_job(ws, link_relation="author_affiliation", rho=0.3) for ws in WORLDS]
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    ap.add_argument("--arm", default="a2", choices=("a2", "a1")); ap.add_argument("--with-affiliation-link", action="store_true")
    o = ap.parse_args()
    if o.arm == "a1":
        js = jobs_a1(o.with_affiliation_link)
        label = f"approach 1, stage {STAGE_A1}"
    else:
        a, b = jobs()
        js = a + b
        label = f"A {len(a)}, B {len(b)}"
    with open(o.out, "w") as fh:
        for j in js:
            fh.write(json.dumps(j, sort_keys=True) + "\n")
    print(f"{len(js)} jobs -> {o.out}  ({label})")


if __name__ == "__main__":
    main()
