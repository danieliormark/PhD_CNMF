#!/bin/bash
# Study B, stage 4: 200 fits (no genre hyperedges) at study A's settings, post-processing and the stage-4 analysis, on an incline node
# (owner 2026-12-16: "you can run study B"; RL-669). Same numeric environment as fit/slurm/submit_stage.sh. nice 10, WORKERS processes.
# Fits without result.json only are run again. Usage: WORKERS=12 bash fit/slurm/B_stage4_incline.sh
set -euo pipefail
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh; conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:${LD_LIBRARY_PATH:-}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export ATEN_CPU_CAPABILITY=default MKL_CBWR=COMPATIBLE M1_STUDY=B
W=${WORKERS:-12}; OUT=/mnt/hum01-rds/Basov/p91688di/m1_fits; JOBS=fit/slurm/jobs_B_stage4.jsonl
[ "$(wc -l < $JOBS)" -eq 200 ] || { echo "expected 200 jobs"; exit 1; }
echo "fits start $(date '+%F %T') on $(hostname), $W workers"
nice -n 10 python -u -m fit.run_fit --jobs "$JOBS" --out "$OUT" --only "$(seq -s, 0 199)" --per-task "$W"
echo "fits end $(date '+%F %T')"
nice -n 10 python -u -m fit.align --stages B_stage4 --root "$OUT"
nice -n 10 python -u -m fit.aggregate --root "$OUT" --stage B_stage4
M1_ALIGNED=1 nice -n 10 python -u -m fit.aggregate --root "$OUT" --stage B_stage4
echo "post-processing end $(date '+%F %T')"
mkdir -p fit/results/stage4_B
nice -n 10 python -u -m fit.stage4_analysis --stage B_stage4 --workers "$W" --out-dir fit/results/stage4_B > fit/results/stage4_B/stage4_analysis_run.log 2>&1
echo "analysis end $(date '+%F %T')"
