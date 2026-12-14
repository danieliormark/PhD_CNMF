

### RL-633 — 2026-12-14 — flag behaviour confirmed; selection record of the reported model (owner DECIDED)
Owner: "When the flag fires, the script still reports the next eligible seed of the mode, with the flag beside it. - this
is the desired behaviour. At the same time, I think it is also important to know if the reported model is the one
originally selected or it was not the first choice, so we should know which models were flagged/rejected by vetos".
`fit/stage4_analysis.py` step 3 now records, per approach: first-choice seed, whether the reported model is the first
choice, its rank in the mode, the seeds rejected before it (with failing vetoes), the full ranking of the largest mode
(mean A_adj in the mode, loss rank, vetoes failed, chosen), and the lowest-loss seed overall with any veto it fails; step 1
lists the failing seeds of each check. The log prints the selection line. Spec §4 updated. Smoke-tested (forced gate
failure: "NOT the first choice (rank 2); rejected before it: seed 1 (gate)"). Still NOT submitted.
