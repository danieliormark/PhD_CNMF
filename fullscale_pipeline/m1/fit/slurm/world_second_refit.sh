#!/bin/bash
# Second refit of no-link worlds with another seed (ticket 107; owner 2026-12-11: "yes, prepare the 20-fit second-refit
# job"; RL-566/567). Job list built by fit/world_second_refit_jobs.py: the saved spec of the original fit of no-link worlds
# 1-10 of the article x article approach (stage planted_offdiag) and of the author-facet approach (stage
# planted_bridges_a1), unchanged except seed + 100 and stage world_second_refit. Checked (RL-567): rerunning the original
# jobs with the current code reproduces their saved data-loss history exactly for 40 epochs (max |diff| 0.0), so the world
# data and code path are unchanged and the second refit differs only by its seed.
# 20 fits, 3 array tasks x 8 fits (one thread each); K-4 fits take about 5-10 min, so about 2-4 CPU-hours.
# Readings afterwards on incline: python fit/world_second_refit_readings.py fit/results/stage2/world_second_refit.json
# Re-submitting skips finished fits. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/world_second_refit.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_world_second_refit.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
