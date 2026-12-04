#!/bin/bash
# Planted off-diagonal test at K 4 (ticket 107; owner 2026-12-04: "please start building the planted off-diagonal test at
# K4"; design doc 2026-12-04, RL-485). Approach 2, K_true = 4, the trial's sizes, missing rows and hold-out rules; worlds
# from fit/planted_offdiag.py (planted truth "fitted" = a real stage-2 K-4 fit, "synthetic" = code-check-type memberships);
# links planted at rho 0 / 0.1 / 0.3 / 0.6 in one relation at a time (each of the five approach-2 relations, RL-486); density × 1 / × 4; production start (S3
# at 10 %) vs planted-truth start; 5 world seeds. Fit settings = the approach-2 K-4 stage-2 fits at r* (KL, fraction 0.03,
# float32, warm-up 300, 8,000-epoch ceiling; lambda_child at r* = 0.3 for "fitted", 0 for "synthetic").
# 720 fits (320 per truth source + 80 bridging: fitted truth with lambda_child = 0, production start, density × 1, RL-488);
# 5–6.5 min each in the test fits (RL-485), ≈ 73 CPU-hours. Chain:
#   1. fits: 90 array tasks × 8 fits (one thread each);
#   2. readings: fit/planted_offdiag_analysis.py -> fit/results/planted_offdiag/readings.json
# Re-submitting skips finished fits. Only after the owner's decision on the truth source(s). From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/planted_offdiag.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_planted_offdiag.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
AID=$(sbatch --parsable --job-name=m1_planted_analysis --dependency=afterany:$JID --cpus-per-task=10 --time=12:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_planted_analysis_%j.out --error=$PWD/logs/m1_planted_analysis_%j.err --export=ALL planted_offdiag_analysis.sh)
echo "readings job $AID (starts after all fit tasks end)"
