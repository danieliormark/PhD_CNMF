#!/bin/bash
# Step 2 of the journal–semantic exploration (fit/d1_journal_semantic.py subsets; RL-437): child×article held-out gain
# by the article's journal (Frontiers in Psychology + Scientific Reports; journals with ≥ 50 trial articles; others) for
# no journals / binary journals × main weighting / semantic share 0.65, K 5 / 8 / 13, both approaches, 1,200 saved fits
# (≈ 3 s each, ≈ 1–2 CPU-hours; 16 workers, ≈ 15 min wall). Writes fit/results/stage1/d1_journal_semantic_subsets.json.
# Run from a CSF3 login node:  bash /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/d1_journal_semantic.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm
mkdir -p logs ../results/stage1
export WORKERS=16 STAGE=stage1
export OUTFILE=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/results/stage1/d1_journal_semantic_subsets.json
JID=$(sbatch --parsable --cpus-per-task=$WORKERS --mem-per-cpu=4G --time=2:00:00 --export=ALL submit_d1_journal_semantic.sh)
echo "journal–semantic job $JID submitted ($STAGE → $OUTFILE)"
