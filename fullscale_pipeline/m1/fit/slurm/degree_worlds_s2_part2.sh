#!/bin/bash
# Seesaw no-link yardstick, step 2: existence test (file/stage name degree_worlds_s2; "stage 2" before RL-596), part 2 (worlds 21-50): W2 worlds (owner 2026-12-12: "W2 is more rigorous so I agree to
# use it"), both approaches, M 50 fits per world = 10 hold-out groups (drawn inside the world) x 5 starts, matching the
# real side's 10 groups x seeds 1-5 (owner: "we can afford M50 if this expected to give an advantage"; RL-585/586).
# Job list: fit/degree_worlds_jobs.py stage2 --type W2 --approaches 2,1 --seeds-per-group 5 --aa-values rank.
# 3000 fits in 375 array tasks x 8 fits (one thread each); about 10-15 min per fit incl. world generation, so about
# 540 CPU-hours. Re-submitting skips finished fits. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/degree_worlds_s2_part2.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_degree_worlds_s2_part2.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
