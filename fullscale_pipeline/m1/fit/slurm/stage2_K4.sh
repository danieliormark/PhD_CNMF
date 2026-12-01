#!/bin/bash
# Stage 2, band edge below K 5 (ticket 107; owner 2026-12-01: "plese prepare the code for calibrating and fitting at k=4").
# K 4 was never fitted: the coarse grid is 3, 5, 8, 13, 20 and stage 2 filled only integers inside stage 1's bands (K 3 is
# outside them). Under the owner's parsimony rule (smallest K not worse) the smallest K in the band is 4 or 5.
# Same design as stage 2's new K (option A, RL-445): both approaches, J* = binary journal matrix, r grid 0 / 0.3 / 0.45 /
# 0.6 / 1.0, λ_child = r × basis (interpolated on log K between the measured K 3 and K 5 bases; exact basis from the K-4
# r = 0 fits), 10 hold-out groups × 5 seeds, settings as stage 1 (KL, start S3 at 10 %, fraction 0.03, float32, warm-up
# 300, 8,000-epoch ceiling). 500 fits. The fits at the r* that rule C picks ARE the K-4 fits: no second fitting round.
# Chain (each step starts after the previous one):
#   1. fits: 63 array tasks × 8 fits (one thread each);
#   2. post-processing: alignment of the community numbering, aggregation (as fitted and aligned);
#   3. analysis: rule C at K 4, then the K protocol (D2, option b, reading B1) over every K of J* including K 4, journal
#      check and idea coherence at the candidates -> fit/results/stage2/stage2_analysis_K4.{json,log}.
# Re-submitting skips finished fits. Run from a CSF3 login node:
#   bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage2_K4.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs
export JOBS=$PWD/jobs_stage2_K4.jsonl OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits PER_TASK=8 STAGE=stage2_K4
N=$(wc -l < "$JOBS"); TASKS=$(( (N + PER_TASK - 1) / PER_TASK ))
JID=$(sbatch --parsable --array=0-$((TASKS - 1)) --cpus-per-task=8 --mem-per-cpu=8G --time=24:00:00 --export=ALL submit_stage.sh)
echo "fit array job $JID submitted ($N fits, $TASKS tasks)"
PID=$(sbatch --parsable --job-name=m1_stage2_K4_post --dependency=afterany:$JID --cpus-per-task=2 --time=24:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage2_K4_post_%j.out --error=$PWD/logs/m1_stage2_K4_post_%j.err --export=ALL submit_stage1_post.sh)
echo "post-processing job $PID (alignment, aggregation; starts after all fit tasks end)"
AID=$(sbatch --parsable --job-name=m1_stage2_K4_analysis --dependency=afterok:$PID --cpus-per-task=2 --time=24:00:00 --mem-per-cpu=8G \
      --output=$PWD/logs/m1_stage2_K4_analysis_%j.out --error=$PWD/logs/m1_stage2_K4_analysis_%j.err --export=ALL stage2_K4_analysis.sh)
echo "analysis job $AID (rule C at K 4, K protocol over all K; starts after post-processing succeeds)"
