# Jobs for the seesaw no-link yardstick (RL-578; steps renamed RL-596: "Stage 1" below = step 1: choice of world type,
# "Stage 2" = step 2: existence test; unrelated to the M1 pipeline stages; owner 2026-12-11: "I approve your staged reccomendation ... once updated
# you can start constructing the job(s)"; plan RL-577, design plans/ticket107_layer2/degree_preserving_worlds.md §7).
#
# Every job is the saved spec of the ORIGINAL fit of a W0 no-link world (as fit/world_second_refit_jobs.py, RL-567):
#   article×article approach: stage planted_offdiag, fitted truth, no link, production start, density 1 (world seeds 1-50,
#   fit seed = world seed); author-facet approach: stage planted_bridges_a1, no link, no bridges (world seeds 1-10).
# Only the world type, the stage, the seed and (stage 2) the hold-out group change; the truth, the fit settings and the
# world seed stay, so W0 / W1 / W2 of one world seed share the truth (paired comparison).
#
# Stage 1 (choose the world type; 80 fits): W1 (real tie counts, zero-truncated Poisson count values) and W2 (real tie
#   counts, real values carried with the damped-side entity) x both approaches x worlds 1-10 x two seeds (the original
#   seed and seed + 100, as W0's original fit and its RL-567 second refit). Stage "degree_worlds_s1".
# Stage 2 (the yardstick; after stage 1 has chosen the type): the chosen type x worlds 1..N of one approach x hold-out
#   groups 0-9 (world key "holdout_group": the trial's ten disjoint groups drawn inside the world, group h hidden) with
#   one start each (seed 10_000 + 10 x world seed + h). Stage "degree_worlds_s2". Both approaches (owner 2026-12-11,
#   RL-580: "we should add the arm" for the author-facet approach); author-facet worlds 11-50 have no original W0 fit, so
#   their spec is world 1's with the world seed changed (template()). The matching real statistic (RL-578):
#   one real stage-2 K-4 fit per hold-out group, the lowest seed of each group, fixed in advance.
#
# W2 article×article values: world key "aa_values" — "carry" (option (a), RL-570) or "rank" (option (b)); owner to
#   decide; passed with --aa-values and recorded in each job.
# Usage (fullscale_pipeline/m1):
#   python -m fit.degree_worlds_jobs stage1 --aa-values carry|rank --out fit/slurm/jobs_degree_worlds_s1.jsonl
#   python -m fit.degree_worlds_jobs stage2 --type W1|W2 --approach 2 --worlds 50 [--aa-values ...] --out ...
#   M 50 (RL-586): ... stage2 --type W2 --approaches 2,1 --seeds-per-group 5 --first-world 1 --worlds 20 --aa-values rank
import argparse, glob, json, os

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
STAGES = {2: "planted_offdiag", 1: "planted_bridges_a1"}
TYPES = {"W1": {"degrees": "real", "values": "count"}, "W2": {"degrees": "real", "values": "real"}}


def originals(approach):
    """{world seed: (fit dir, job)} of the original W0 no-link world fits of one approach."""
    out = {}
    for d in sorted(glob.glob(f"{ROOT}/{STAGES[approach]}/*")):
        if not os.path.exists(d + "/measures.json"):
            continue
        job = json.load(open(d + "/spec.json"))["job"]; w = job["world"]
        if (w["truth"] == "fitted" and w["rho"] == 0.0 and w.get("start", "production") == "production"
                and w.get("density", 1.0) == 1.0 and not w.get("bridges") and w.get("lambda_child") is None
                and int(w.get("approach", 2)) == approach and "degrees" not in w and "holdout_group" not in w):
            ws = int(w["world_seed"])
            assert ws not in out, ("two original fits of one world", ws)
            out[ws] = (d, job)
    return out


def world_job(job, d, wtype, stage, seed, aa_values, holdout_group=None):
    j = json.loads(json.dumps(job))
    j["world"].update(TYPES[wtype])
    if wtype == "W2" and int(j["approach"]) == 2:
        j["world"]["aa_values"] = aa_values
    if holdout_group is not None:
        j["world"]["holdout_group"] = int(holdout_group)
    j["seed"] = int(seed); j["stage"] = stage; j["w0_of"] = os.path.basename(d)
    return j


def stage1(aa_values):
    js = []
    for approach in (2, 1):
        orig = originals(approach)
        for ws in range(1, 11):
            d, job = orig[ws]
            for wtype in ("W1", "W2"):
                for seed in (int(job["seed"]), int(job["seed"]) + 100):
                    js.append(world_job(job, d, wtype, "degree_worlds_s1", seed, aa_values))
    return js


def template(orig, ws):
    """(fit dir, job) for world seed ws: the original fit's spec where one exists; otherwise (author-facet worlds 11-50,
    RL-580) world 1's spec with world_seed and seed set to ws — the original specs of one approach differ only in these
    two keys (checked RL-580), and planted_offdiag.truth_fit_dir supplies truths for world seeds 1-50 of both approaches."""
    if ws in orig:
        return orig[ws]
    d, job = orig[1]
    j = json.loads(json.dumps(job)); j["world"]["world_seed"] = int(ws); j["seed"] = int(ws)
    return d, j


def stage2(wtype, approach, n_worlds, aa_values, seeds_per_group=1, first_world=1):
    """Worlds first_world..n_worlds x hold-out groups 0-9 x seeds_per_group starts. Seed of start j (0-based) of group h
    in world ws: 10_000 x (j + 1) + 10 x ws + h (j = 0 is the RL-579 one-start seed; ranges of different j are
    disjoint because 10 x ws + h < 10_000). M 50 (RL-586; owner: "we can afford M50 if this expected to give an
    advantage") = 10 groups x 5 starts, matching the real side's 10 groups x seeds 1-5 (all 50 real stage-2 K-4 fits)."""
    orig = originals(approach)
    js = []
    for ws in range(first_world, n_worlds + 1):
        d, job = template(orig, ws)
        for h in range(10):
            for j in range(seeds_per_group):
                js.append(world_job(job, d, wtype, "degree_worlds_s2", 10_000 * (j + 1) + 10 * ws + h, aa_values, h))
    return js


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=("stage1", "stage2")); ap.add_argument("--out", required=True)
    ap.add_argument("--aa-values", choices=("carry", "rank"), required=True)
    ap.add_argument("--type", choices=("W1", "W2")); ap.add_argument("--approach", type=int, default=2)
    ap.add_argument("--worlds", type=int, default=50); ap.add_argument("--first-world", type=int, default=1)
    ap.add_argument("--seeds-per-group", type=int, default=1)
    ap.add_argument("--approaches", default=None, help="comma list, e.g. 2,1 (overrides --approach)")
    a = ap.parse_args()
    if a.stage == "stage1":
        js = stage1(a.aa_values); assert len(js) == 80, len(js)
    else:
        assert a.type, "--type is required for stage 2"
        aps = [int(x) for x in a.approaches.split(",")] if a.approaches else [a.approach]
        js = [j for ap_ in aps for j in stage2(a.type, ap_, a.worlds, a.aa_values, a.seeds_per_group, a.first_world)]
    from fit.run_fit import job_id
    ids = [job_id(j) for j in js]
    assert len(set(ids)) == len(ids), "duplicate job ids"
    existing = [i for i in ids if glob.glob(f"{ROOT}/*/{i}")]
    assert not existing, ("jobs already exist", existing[:3])
    with open(a.out, "w") as fh:
        for j in js:
            fh.write(json.dumps(j, sort_keys=True) + "\n")
    print(len(js), "jobs ->", a.out)
