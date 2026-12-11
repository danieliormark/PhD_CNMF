# Second refit of no-link worlds with another seed (ticket 107; owner 2026-12-11: "yes, prepare the 20-fit second-refit
# job"; proposed in RL-566). Purpose: a like-for-like comparison of re-estimation — two refits of the SAME world (same
# data, different fit seed) vs two real fits of the same data with different seeds (RL-566 found world refits recover
# articles' profiles much more faithfully (overlap 0.92-0.96) than two real seeds agree (0.70-0.82), but truth -> estimate
# is not comparable with estimate -> estimate).
# Jobs: the saved spec of each original world fit, unchanged except "seed" (+ 100; init and the fit's own randomness;
# the world's ties depend only on the world spec, so the data are the same) and "stage" ("world_second_refit"):
#   article x article approach: stage planted_offdiag, fitted truth, no link, production start, density 1, worlds 1-10;
#   author-facet approach: stage planted_bridges_a1, fitted truth, no link, no bridges, worlds 1-10.
# Usage (fullscale_pipeline/m1): python -m fit.world_second_refit_jobs --out fit/slurm/jobs_world_second_refit.jsonl
import argparse, glob, json, os

ROOT = "/mnt/hum01-rds/Basov/p91688di/m1_fits"
SEED_OFFSET = 100
STAGE = "world_second_refit"


def originals():
    out = []
    for stage, approach in (("planted_offdiag", 2), ("planted_bridges_a1", 1)):
        for d in sorted(glob.glob(f"{ROOT}/{stage}/*")):
            if not os.path.exists(d + "/measures.json"):
                continue
            job = json.load(open(d + "/spec.json"))["job"]; w = job["world"]
            if (w["truth"] == "fitted" and w["rho"] == 0.0 and w.get("start", "production") == "production"
                    and w.get("density", 1.0) == 1.0 and not w.get("bridges") and w.get("lambda_child") is None
                    and int(w.get("approach", 2)) == approach and 1 <= int(w["world_seed"]) <= 10):
                out.append((approach, int(w["world_seed"]), d, job))
    return sorted(out, key=lambda t: (t[0], t[1]))


def jobs():
    js = []
    for approach, ws, d, job in originals():
        j = dict(job); j["seed"] = int(job["seed"]) + SEED_OFFSET; j["stage"] = STAGE
        j["second_refit_of"] = os.path.basename(d)
        js.append(j)
    return js


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args()
    js = jobs()
    assert len(js) == 20, len(js)
    with open(a.out, "w") as fh:
        for j in js:
            fh.write(json.dumps(j, sort_keys=True) + "\n")
    print(len(js), "jobs ->", a.out)
