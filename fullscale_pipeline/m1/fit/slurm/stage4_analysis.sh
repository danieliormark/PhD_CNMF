#!/bin/bash --login
# Stage 4 — analysis of the final refit (fit/stage4_analysis.py; spec plans/ticket107_layer2/stage4_analysis_spec.md,
# decisions RL-622–630; written before any stage-4 measurement was read). No fits. Reads the 200 stage-4 fits on RDS
# (100 seeds per approach) and the post-processing's _aggregate_aligned.json; writes fit/results/stage4/
# stage4_analysis.{json,log}, figures/*.png and stage4_pair_matrices.npz; per-entity arrays go to RDS
# (m1_fits/stage4/_analysis/). Estimate ≈ 30–60 min on 16 cores (4,950 seed pairs per approach, 10,000 cross pairs).
# Run from a CSF3 login node (the stage-4 fits and their post-processing have finished):
#   sbatch /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/stage4_analysis.sh
#SBATCH --job-name=m1_stage4_analysis
#SBATCH --partition=multicore
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --time=04:00:00
#SBATCH --mem-per-cpu=4G
#SBATCH --output=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage4_analysis_%j.out
#SBATCH --error=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1/fit/slurm/logs/m1_stage4_analysis_%j.err
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
mkdir -p fit/results/stage4
PYTHONPATH=. python -u -m fit.stage4_analysis --workers "${SLURM_CPUS_PER_TASK:-16}" --out-dir fit/results/stage4 \
    2>&1 | tee fit/results/stage4/stage4_analysis_run.log
