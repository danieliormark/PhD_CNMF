#!/bin/bash
# Stage 3 at K 6 — fits of the pre-registered comparisons 3b (A1), 3c (N), 3d (semantic share 0.65 at J* and without the
# journal matrix); 3a reuses the stage-2 fits (ticket 107; owner 2026-12-04: "please start building stage 3"; RL-490).
# 450 fits: as K 4 plus the W1 reference without journals (arm J1, 100 fits, needed by 3d). References reused: stage-2 J2 K-6 fits at r* 0.3. K 6 is the reserve resolution (RL-482); owner's condition: only if it runs in parallel without extra wall time. ≈ 95 CPU-hours.
# Jobs: fit/stage3.py (copies of the stage-2 J2 jobs at r*, only the arm changed). Chain:
#   1. fits: array tasks × 8 fits (one thread each), stage stage3_K6;
#   2. post-processing: alignment of the community numbering, aggregation (as fitted and aligned).
# The comparison analysis is written separately (specification to the owner first). Re-submitting skips finished fits.
# From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage3_K6.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_stage3_K6.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8 STAGE=stage3_K6
N=$(wc -l < "$JOBS"); [ "$N" -eq 450 ] || { echo "expected 450 jobs, found $N"; exit 1; }
TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
PID=$(sbatch --parsable --job-name=m1_stage3_K6_post --dependency=afterany:$JID --cpus-per-task=2 --time=24:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage3_K6_post_%j.out --error=$PWD/logs/m1_stage3_K6_post_%j.err --export=ALL submit_stage1_post.sh)
echo "post-processing job $PID (alignment, aggregation; starts after all fit tasks end)"
