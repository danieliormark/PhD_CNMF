#!/bin/bash
# Planted mixed entities ("planted bridges", proposal 3; ticket 107, RL-516; owner 2026-12-07: "I think now we can move
# towards proposal 3 Please prepare the csf code"). Job list built by fit/planted_bridges_jobs.py (header explains the arms):
#   Arm A, 80 fits: bridges in article / child / organisation / journal x partner share 0.25 / 0.5 x world seeds 1-10;
#   Arm B, 20 fits: article bridges x share 0.25 / 0.5 plus an article x article community link at rho 0.3, worlds 1-10.
# Stage planted_bridges. 100 fits, 13 array tasks x 8 fits (one thread each); about 5-10 min per fit, about 10-15
# CPU-hours. Readings are run afterwards on incline (no chained job). Re-submitting skips finished fits.
# From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/planted_bridges.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_planted_bridges.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
