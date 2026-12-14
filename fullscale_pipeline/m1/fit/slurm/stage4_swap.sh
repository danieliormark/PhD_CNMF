#!/bin/bash
# Stage 4 — graded cross-domain swap at the final settings (ticket 107; owner 2026-12-14, O8: "I approve to run"; confirmation
# only). Jobs: fit/stage4.py swap (the stage-4 jobs with arm swap_p = 0.25 / 0.5 / 0.75 / 1, banded swap, seeds 1–10 per
# approach; p = 0 = stage-4 seeds 1–10). 80 fits ≈ 3–5 CPU-hours (stage-4 fits took ≈ 2 min each, RL-621). Chain:
#   1. fits: 10 array tasks × 8 fits (one thread each), stage stage4_swap;
#   2. post-processing: alignment of the community numbering, aggregation (as fitted and aligned).
# Read with the decided swap measures in the stage-4 analysis. Re-submitting skips finished fits. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage4_swap.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_stage4_swap.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8 STAGE=stage4_swap
N=$(wc -l < "$JOBS"); [ "$N" -eq 80 ] || { echo "expected 80 jobs, found $N"; exit 1; }
TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=12:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
PID=$(sbatch --parsable --job-name=m1_stage4_swap_post --dependency=afterany:$JID --cpus-per-task=2 --time=12:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage4_swap_post_%j.out --error=$PWD/logs/m1_stage4_swap_post_%j.err --export=ALL submit_stage1_post.sh)
echo "post-processing job $PID (alignment, aggregation; starts after all fit tasks end)"
