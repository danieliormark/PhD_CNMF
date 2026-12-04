# Stage 3 — pre-registered comparisons at J* (binary journals), K₁ = K₂ = 4, K 6 as the reserve resolution (ticket 107;
# owner 2026-12-04: "The re-check is submitted; please start building stage 3"; plan plans/ticket107_layer2/
# test_architecture.txt, STAGE 3; K decision RL-482; K 6 only if it runs in parallel without extra wall time, RL-482/487).
#
#   3a approach 1 vs approach 2 (L2.5)  — no new fits: the stage-2 J2 fits at r*(K) of both approaches
#   3b arm A1, both approaches            — semantic half split 0.7 / 0.3 (child×parent 0.35, child×article 0.15), 2026-11-02
#   3c arm N, approach 2                  — without article×article (the other social matrices 1/4 each), L2.4, 2026-11-02
#   3d semantic share 0.65, both approaches, at J* and without the journal matrix (RL-403, RL-438): arms J2_s065, J1_s065;
#      references J2 (stage-2 fits) and J1 (K 4: the D1 re-check fits, stage2_recheck; K 6: fitted here, arm J1)
#
# Every job is a copy of the stage-2 J2 job at (approach, K, r*(K)) — same λ_child (absolute), basis, start, hold-out
# group and seed — with only the arm (and the stage name) changed: stage 1's convention that the arms at a K share r*
# (RL-375) and that the 0.65 arm keeps W1's λ (RL-403 P6). arm["j"] names the arm (ignored by the fit).
# Usage (fullscale_pipeline/m1): PYTHONPATH=. python -m fit.stage3 jobs --K 4 --out fit/slurm/jobs_stage3_K4.jsonl
import argparse, json

ARMS = {                                                 # name: (approaches, arm keys passed to data.fit_data)
    "J2_A1": ((1, 2), {"semantic_split": [0.7, 0.3]}),
    "J2_N": ((2,), {"drop": ["article_article"]}),
    "J2_s065": ((1, 2), {"mass_weights": True, "semantic_pull": 0.65}),
    "J1_s065": ((1, 2), {"use_journal": False, "mass_weights": True, "semantic_pull": 0.65}),
    "J1": ((1, 2), {"use_journal": False}),              # W1 reference without journals; K 4 has it (stage2_recheck)
}
R_STAR = {(1, 4): 0.3, (2, 4): 0.3, (1, 6): 0.3, (2, 6): 0.3}   # stage2_analysis(_K4).json r_star_new_K, read 2026-12-04
BASE = {4: "fit/slurm/jobs_stage2_K4.jsonl", 6: "fit/slurm/jobs_stage2.jsonl"}


def jobs(K, arms=None, stage=None):
    stage = stage or ("stage3" if K == 4 else f"stage3_K{K}")   # own folder per K: post-processing jobs never share one
    arms = arms or [a for a in ARMS if not (a == "J1" and K == 4)]
    base = [json.loads(l) for l in open(BASE[K])]
    out = []
    for name in arms:
        apps, keys = ARMS[name]
        for j in base:
            if j["K"] != K or j["approach"] not in apps or j["arm"].get("j") != "J2" \
                    or j["arm"].get("r") != R_STAR[(j["approach"], K)]:
                continue
            keep = {k: v for k, v in j["arm"].items() if k in ("r", "basis", "basis_source")}
            out.append(dict(j, stage=stage, arm=dict(keys, j=name, **keep)))
    return out


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("jobs"); p.add_argument("--K", type=int, required=True); p.add_argument("--out", required=True)
    p.add_argument("--arms", default="")
    a = ap.parse_args()
    if a.cmd == "jobs":
        js = jobs(a.K, [x for x in a.arms.split(",") if x] or None)
        with open(a.out, "w") as fh:
            for j in js:
                fh.write(json.dumps(j, sort_keys=True) + "\n")
        print(f"{len(js)} jobs -> {a.out} (not submitted)")


if __name__ == "__main__":
    main()
