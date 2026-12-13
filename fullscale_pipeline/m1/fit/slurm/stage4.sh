#!/bin/bash
# Stage 4 — final refit on all data (no hidden cells), 100 seeds per approach at K 4 (ticket 107; RL-438, RL-497, RL-501).
# Settings: K 4, W1, binary journal ties (J2), semantic split A0 (0.25 / 0.25), article×article kept in approach 2, both
# approaches; λ_child as the stage-2 / stage-3 K-4 fits (r* 0.3; 702.80 / 646.13). Jobs: fit/stage4.py (RL-620).
# 200 fits ≈ 20–35 CPU-hours (RL-499 estimate; stage-3 fits took 7–9 min each). Chain:
#   1. fits: array tasks × 8 fits (one thread each), stage stage4;
#   2. post-processing: alignment of the community numbering, aggregation (as fitted and aligned).
# The stage-4 analysis (reported model per approach, modes, stopping score, per-entity measures) is written separately;
# the mode-detection procedure is to be fixed before the fits are read (RL-500/502). Re-submitting skips finished fits.
# From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage4.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_stage4.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8 STAGE=stage4
N=$(wc -l < "$JOBS"); [ "$N" -eq 200 ] || { echo "expected 200 jobs, found $N"; exit 1; }
TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
PID=$(sbatch --parsable --job-name=m1_stage4_post --dependency=afterany:$JID --cpus-per-task=2 --time=24:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage4_post_%j.out --error=$PWD/logs/m1_stage4_post_%j.err --export=ALL submit_stage1_post.sh)
echo "post-processing job $PID (alignment, aggregation; starts after all fit tasks end)"
