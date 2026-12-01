#!/bin/bash --login
# Stage 2 with K 4 — the pre-registered stage-2 analysis re-run with the K-4 fits (owner 2026-12-01). Submitted by
# stage2_K4.sh after its post-processing; can also be run alone: sbatch stage2_K4_analysis.sh
#SBATCH --job-name=m1_stage2_K4_analysis
#SBATCH --partition=multicore
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --output=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage2_K4_analysis_%j.out
#SBATCH --error=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage2_K4_analysis_%j.err
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PYTHONPATH=. python -u -m fit.stage2_analysis --extra-stage stage2_K4 --journal \
    --out fit/results/stage2/stage2_analysis_K4.json | tee fit/results/stage2/stage2_analysis_K4.log
echo "stage-2 analysis with K 4 done: fit/results/stage2/stage2_analysis_K4.{json,log}"
