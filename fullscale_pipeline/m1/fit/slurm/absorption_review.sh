#!/bin/bash
# Fits for the external review of the community-link absorption reading (ticket 107; RL-510 assessment, RL-511 build;
# owner 2026-12-06: "I approve tests a-f as well as g-h. If csf is needed let me know"). Job list built by
# fit/absorption_review_jobs.py (header explains every arm):
#   (g) 285 planted fits: fitted-truth no-link worlds 6-50, fitted-truth community links in each of the five relations at
#       rho 0.1 / 0.3 / 0.6 worlds 6-20, synthetic-truth no-link worlds 6-20 (stage planted_offdiag);
#   (h1) 100 real-data K-4 fits, both approaches, 10 hold-out groups: random start and 50 % off-diagonal start (2 seeds
#       per group, paired with the stage-2 production fits), every core held diagonal (1 seed per group) (stage core_start_K4);
#   (h2) 25 planted fits, every core held diagonal: no-link, child x article and article x article at rho 0.3 / 0.6,
#       worlds 1-5 (stage planted_offdiag_diag).
# 410 fits, 52 array tasks x 8 fits (one thread each); about 5-10 min per fit (random starts may run longer), about
# 40-60 CPU-hours. Readings are run afterwards on incline (no chained job). Re-submitting skips finished fits.
# From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/absorption_review.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_absorption_review.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
