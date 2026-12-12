#!/bin/bash
# Seesaw no-link yardstick, step 1: choice of world type (file/stage name degree_worlds_s1; called "stage 1 of the staged
# no-link yardstick" before RL-596) (ticket 107; owner 2026-12-11: "I approve your staged reccomendation"; RL-577,
# RL-578; design plans/ticket107_layer2/degree_preserving_worlds.md §7). Job list built by fit/degree_worlds_jobs.py
# stage1: degree-preserving no-link worlds W1 (count values) and W2 (real values carried) x both approaches x worlds 1-10
# x two seeds (original and + 100) = 80 fits, each the saved spec of the original W0 world fit with only the world type,
# stage (degree_worlds_s1) and seed changed. World generation (swap chain, about 2 min) runs inside each fit job.
# 80 fits, 10 array tasks x 8 fits (one thread each); K-4 fits take about 8-14 min (RL-568), so about 15 CPU-hours.
# Re-submitting skips finished fits. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/degree_worlds_s1.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_degree_worlds_s1.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
