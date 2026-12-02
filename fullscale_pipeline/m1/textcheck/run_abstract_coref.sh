#!/bin/bash
# Abstract-similarity check (RL-461/463): P6 v2 coreference (coref_resolution_v2.py, unchanged; v3.1 matcher) on the
# abstract blocks of the 599 model articles with a focal sentence there, locally on incline as the A3 part-2 P6 run:
# self-test, 6 shards × 3 threads, merge, then the P7 keep rule. Rough cost: 3,395 sentences × ≈ 0.55 s ≈ 35 min of
# one shard's time, ≈ 8–10 min wall with 6 shards (+ model loading). Outputs: R/m1_textcheck/abstracts/p6/, focal_text.jsonl.
set -euo pipefail
O=/mnt/hum01-rds/Basov/p91688di/m1_textcheck/abstracts
source $HOME/miniconda3/etc/profile.d/conda.sh; conda activate tensor_env
export LD_LIBRARY_PATH=$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-} PYTHONPATH=/mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1:$HOME/np1_for_spacy
export OMP_NUM_THREADS=3 MKL_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false
cd /mnt/hum01-home01/p91688di/PhD_CNMF/fullscale_pipeline/m1
mkdir -p $O/p6
python -u -m textcheck.abstracts coref --selftest > $O/p6/selftest.log 2>&1 || { echo "P6 self-test failed: $O/p6/selftest.log"; exit 1; }
for k in 0 1 2 3 4 5; do python -u -m textcheck.abstracts coref --shard $k --nshards 6 --resume > $O/p6/shard_$k.log 2>&1 & done
wait
python -u -m textcheck.abstracts coref --merge --nshards 6 > $O/p6/merge.log 2>&1
python -u -m textcheck.abstracts p7 > $O/p7.log 2>&1
echo "abstract coref + P7 done $(date)"; cat $O/p7_summary.json
