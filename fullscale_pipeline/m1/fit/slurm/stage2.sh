#!/bin/bash
# Stage 2, study A (ticket 107; owner 2026-11-29: "yes, build the stage-2 job list with option A"; RL-438/439/444/445):
# K search at J* = binary journal matrix (both approaches), λ_child calibrated at every new K (option A).
# New K: approach 1 K 6, 7 (inside the stage-1 band 5–8) and 32; approach 2 K 6, 7, 9, 10, 11, 12 (band 5–13) and 32.
# r grid: 0, 0.3, 0.45, 0.6, 1.0 at K ≤ 12; 0, 1.0, 1.5, 2.0 at K 32; λ_child = r × basis (interpolated on log K; exact
# basis from each K's r = 0 fits). 10 hold-out groups × 5 seeds; settings as stage 1 (KL, start S3 at 10 %, fraction 0.03,
# float32, warm-up 300, 8,000-epoch ceiling). 2,400 fits ≈ 2,100 CPU-hours (K 32 ≈ 1,400 of them; estimate from stage 1
# per-K times and the stage-0 K 32 runs). 300 array tasks × 8 fits (one thread each, tasks homogeneous in K), 24 h per
# task. Then, after every fit task ends: alignment and aggregation. Rule C per new K and the K protocol are separate
# scripts (fit/stage2_analysis.py, to be written before the results are read). Re-submitting skips finished fits.
# Run from a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage2.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_stage2.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8 STAGE=stage2
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
PID=$(sbatch --parsable --job-name=m1_stage2_post --dependency=afterany:$JID --cpus-per-task=2 --time=24:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage2_post_%j.out --error=$PWD/logs/m1_stage2_post_%j.err --export=ALL submit_stage1_post.sh)
echo "stage-2 post-processing job $PID (alignment, aggregation; starts after all fit tasks end)"
