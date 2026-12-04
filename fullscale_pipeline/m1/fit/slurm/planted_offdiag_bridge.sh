#!/bin/bash
# Bridging arm of the planted off-diagonal test only (RL-488): fitted truth with lambda_child = 0, 80 fits = job-list
# lines 641-720 of jobs_planted_offdiag.jsonl = array tasks 80-89 (task i runs lines 8i+1 .. 8i+8). For use when the
# first 640 fits were already submitted with the earlier version of planted_offdiag.sh. Then re-runs the readings over
# all finished planted fits (overwrites readings.json), after the bridge tasks and, if its job ID is given, after the
# main array too. From a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/planted_offdiag_bridge.sh [MAIN_ARRAY_JOB_ID]
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_planted_offdiag.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8
N=$(wc -l < "$JOBS"); [ "$N" -eq 720 ] || { echo "expected 720 jobs, found $N"; exit 1; }
JID=$(sbatch --parsable --array=80-89 --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "bridge fit array job $JID submitted (80 fits, tasks 80-89)"
DEP="afterany:$JID"; [ -n "${1:-}" ] && DEP="$DEP:$1"
AID=$(sbatch --parsable --job-name=m1_planted_analysis --dependency=$DEP --cpus-per-task=10 --time=12:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_planted_analysis_%j.out --error=$PWD/logs/m1_planted_analysis_%j.err --export=ALL planted_offdiag_analysis.sh)
echo "readings job $AID (dependency $DEP)"
