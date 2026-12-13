# Stage 4 — final refit on all data (no hidden cells) at the settings chosen in stages 1–3 (ticket 107; owner 2026-11-28,
# RL-438: "this final refit could be refered as stage 4"; multi-seed design RL-497; 100 seeds per approach at K 4, RL-501).
# Settings (all decided): K 4 (RL-482); W1 relation weights (RL-613); binary journal ties J2 (RL-606/607); semantic split A0
# child×parent 0.25 / child×article 0.25 (RL-619); article×article kept as a fitted relation in approach 2 (RL-615); both
# approaches fitted and reported (RL-612); λ_child = r* 0.3 × the K-4 basis, the same absolute λ as the stage-2 / stage-3
# K-4 fits (702.80 approach 1, 646.13 approach 2; stored in the base jobs).
# Every job is a copy of the stage-2 K-4 J2 job at (approach, r* 0.3, hold-out group 0, seed 1) — same λ_child, basis,
# start (S3 at 10 %, "nndsvd_sub0.8": each seed draws its own 80 % of the anchor ties, 2026-11-12), loss, fraction, dtype,
# warm-up, epoch ceiling and link-start settings — with only group (None = all cells, data.fit_data), stage and seed changed.
# Seeds 1–100 per approach. The fits share nothing but the data, so restarts are exchangeable (RL-500 (4)).
# Not included: the optional graded swap at the final settings (confirmation only; staged plan) — owner's call.
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage4 jobs --out fit/slurm/jobs_stage4.jsonl
import argparse, json

BASE = "fit/slurm/jobs_stage2_K4.jsonl"
K, R_STAR, SEEDS, STAGE = 4, 0.3, range(1, 101), "stage4"
LAMBDA = {1: 702.8033309433991, 2: 646.1258693767483}       # checked against the base jobs below


def jobs(seeds=SEEDS, stage=STAGE):
    base = [json.loads(l) for l in open(BASE)]
    out = []
    for a in (1, 2):
        ref = [j for j in base if j["approach"] == a and j["K"] == K and j["arm"].get("j") == "J2"
               and j["arm"].get("r") == R_STAR and j["group"] == 0 and j["seed"] == 1]
        assert len(ref) == 1, (a, len(ref))
        ref = ref[0]
        assert abs(ref["terms"]["lambda_child"] - LAMBDA[a]) < 1e-6 * LAMBDA[a], (a, ref["terms"])
        assert set(ref["arm"]) <= {"j", "r", "basis", "basis_source"}, ref["arm"]   # J2, W1, A0: no other arm key
        for s in seeds:
            out.append(dict(ref, stage=stage, group=None, seed=s))
    return out


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("jobs"); p.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.cmd == "jobs":
        js = jobs()
        with open(a.out, "w") as fh:
            for j in js:
                fh.write(json.dumps(j, sort_keys=True) + "\n")
        print(f"{len(js)} jobs -> {a.out} (not submitted)")


if __name__ == "__main__":
    main()
