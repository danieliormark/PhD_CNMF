#!/bin/bash
# Planted mixed entities, approach-1 arm (ticket 107; owner 2026-12-07: "I approve the approach-1 arm, please build it";
# RL-517 proposal, RL-518 build). Job list built by fit/planted_bridges_jobs.py --arm a1 (header explains the arm):
#   no-link worlds 1-10 (10); author bridges x partner share 0.25 / 0.5 x worlds 1-10 (20); organisation bridges x share x
#   worlds 1-10 (20); author x article community link at rho 0.3, worlds 1-10 (10). Stage planted_bridges_a1.
# 60 fits, 8 array tasks x 8 fits (one thread each); approach-1 K-4 fits take about 8 min, about 8-10 CPU-hours.
# Readings are run afterwards on incline (no chained job). Re-submitting skips finished fits.
# From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/planted_bridges_a1.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_planted_bridges_a1.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
