#!/bin/bash
# D1 re-check at the final K₁ = K₂ = 4 (ticket 107; owner 2026-12-04: "yes, build the D1 re-check jobs at K 4"; decided
# design RL-430, arms RL-438, K RL-482). The D1 rule applied again to J1 (no journal matrix), J* = J2 (binary journals,
# stage 1's choice) and the second-best J* = J4 (idf-weighted journals) with K 4 as the only candidate K; contradiction
# (J* misleads, J* has a journal problem, or the rule picks another arm) goes to the owner, no automatic switch.
# Fits: J1 and J4 at K 4, both approaches, 10 hold-out groups × 5 seeds = 200, copied from the stage-2 K-4 J2 fits at
# r* = 0.3 (same λ_child, basis, start, groups, seeds; only the journal arm differs, as stage 1's arms shared r* per K);
# the J2 arm reuses those 100 fits (stage2_K4, r 0.3). ≈ 27 CPU-hours (test fits 8 min). Chain:
#   1. fits: 25 array tasks × 8 fits (one thread each), stage stage2_recheck;
#   2. analysis: fit.d1_extra recheck over stage2_K4 + stage2_recheck at r* -> fit/results/stage2/d1_recheck_K4.{json,log}
# Re-submitting skips finished fits. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/d1_recheck_K4.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_d1_recheck_K4.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); [ "$N" -eq 200 ] || { echo "expected 200 jobs, found $N"; exit 1; }
TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
AID=$(sbatch --parsable --job-name=m1_d1_recheck_K4 --dependency=afterany:$JID --cpus-per-task=16 --time=8:00:00 --mem-per-cpu=6G \
      --output=$PWD/logs/m1_d1_recheck_K4_%j.out --error=$PWD/logs/m1_d1_recheck_K4_%j.err --export=ALL d1_recheck_K4_analysis.sh)
echo "re-check analysis job $AID (starts after all fit tasks end)"
