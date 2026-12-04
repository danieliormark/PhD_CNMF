#!/bin/bash --login
# Stage 3 — analysis of the comparisons 3a–3d at one K (fit/stage3_analysis.py; spec
# plans/ticket107_layer2/stage3_analysis_spec.md, O1–O9 decided, RL-494/495). No fits; ≈ 10 min on 16 cores.
# Needs: the stage-3 fits of that K and, at K 4, the D1 re-check fits (stage2_recheck, J1). The script stops with a list
# of missing fits if any arm is incomplete. Run it after the stage-3 post-processing job of that K
# (job name m1_stage3_K4_post / m1_stage3_K6_post):
#   sbatch --cpus-per-task=16 --dependency=afterok:<POST_JOB_ID> \
#       /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage3_analysis.sh 4
#   (or without --dependency once the fits are done; the argument is K: 4 or 6)
#SBATCH --job-name=m1_stage3_analysis
#SBATCH --partition=multicore
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --time=04:00:00
#SBATCH --mem-per-cpu=4G
#SBATCH --output=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage3_analysis_%j.out
#SBATCH --error=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage3_analysis_%j.err
set -euo pipefail
K=${1:?usage: stage3_analysis.sh K (4 or 6)}
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
mkdir -p fit/results/stage3
PYTHONPATH=. python -u -m fit.stage3_analysis --K "$K" --workers "${SLURM_CPUS_PER_TASK:-16}" \
    --out fit/results/stage3/stage3_analysis_K${K}.json | tee fit/results/stage3/stage3_analysis_K${K}.log
