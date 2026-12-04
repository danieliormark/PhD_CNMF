#!/bin/bash --login
# D1 re-check at K 4 — analysis (RL-489). Submitted by d1_recheck_K4.sh; can be run alone:
#   sbatch --cpus-per-task=16 d1_recheck_K4_analysis.sh
#SBATCH --job-name=m1_d1_recheck_K4
#SBATCH --partition=multicore
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --output=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_d1_recheck_K4_%j.out
#SBATCH --error=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_d1_recheck_K4_%j.err
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
mkdir -p fit/results/stage2
PYTHONPATH=. python -u -m fit.d1_extra recheck --d1 fit/results/stage1/d1_analysis.json --final-K 1:4 2:4 \
    --stage-for 4:stage2_K4+stage2_recheck --r-star 1:4=0.3 2:4=0.3 --workers "${SLURM_CPUS_PER_TASK:-16}" \
    --out fit/results/stage2/d1_recheck_K4.json | tee fit/results/stage2/d1_recheck_K4.log
