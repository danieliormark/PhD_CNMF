#!/bin/bash --login
# Readings of the planted off-diagonal test (RL-485). Submitted by planted_offdiag.sh; can be run alone:
#   sbatch --cpus-per-task=10 planted_offdiag_analysis.sh
#SBATCH --job-name=m1_planted_analysis
#SBATCH --partition=multicore
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --output=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_planted_analysis_%j.out
#SBATCH --error=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_planted_analysis_%j.err
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
mkdir -p fit/results/planted_offdiag
PYTHONPATH=. python -u -m fit.planted_offdiag_analysis --stage planted_offdiag --workers "${SLURM_CPUS_PER_TASK:-10}" \
    --out fit/results/planted_offdiag/readings.json | tee fit/results/planted_offdiag/readings.log
