#!/bin/bash
# RL-478: summed-size re-run of the membership-based readings + seed-noise yardstick (owner 2026-12-03). From fullscale_pipeline/m1.
source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh && conda activate tensor_env
export LD_LIBRARY_PATH=$CONDA_PREFIX/lib:$LD_LIBRARY_PATH PYTHONPATH=.
O=fit/results/stage2/weightform
set -x
python -m fit.stage2_seed_yardstick --workers 10 --out $O/seed_yardstick.json
M1_WEIGHT_FORM=squared python -m fit.stage2_vetoes_weightform --workers 10 --out $O/vetoes_squared.json
M1_WEIGHT_FORM=summed python -m fit.stage2_vetoes_weightform --workers 10 --out $O/vetoes_summed.json
M1_WEIGHT_FORM=summed python -m fit.stage2_readings --workers 10 --out $O/stage2_readings_summed.json
M1_WEIGHT_FORM=summed python -m fit.stage2_k_readings --workers 10 --out $O/stage2_k_readings_summed.json
for F in squared summed; do
  M1_WEIGHT_FORM=$F python -m textcheck.abstract_similarity run --approach 1 --K 4,5,6 --out $O/abstract_similarity_A1_$F.json
  M1_WEIGHT_FORM=$F python -m textcheck.abstract_similarity run --approach 2 --K 4,5,6,9 --out $O/abstract_similarity_A2_$F.json
done
M1_WEIGHT_FORM=summed python -m textcheck.abstract_agreement_coauthor --workers 10 --out $O/abstract_agreement_coauthor_summed.json
echo ALL_DONE
