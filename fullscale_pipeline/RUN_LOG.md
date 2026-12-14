

### RL-632 — 2026-12-14 — stability gate becomes a fifth veto for the reported model (owner DECIDED)
Owner asked whether the stage-4 gate works as before; answered: same rule and code (`measures.stability` via
`aggregate.group_checks`, read from `_aggregate_aligned.json`): a seed passes if its mean Track A and mean Track B over its
pairs both exceed the largest chance value (rows shuffled) among those pairs; only change: 99 pairs per seed instead of 4
(stages 1–3), so a less noisy mean and a slightly higher chance bar. Owner: "if a medoid fails the stability [gate], it is a
reason to think about the method quality rather than report the model, therefore I would consider having it as a veto".
Implemented in `fit/stage4_analysis.py`: eligibility = ghost, alignment, T1, mono-domain and the gate; the passing set of
steps 4–6 (RL-631) uses the same five; method-quality flag to the owner if the seed with the highest mean agreement in the
largest mode fails the gate or no seed of that mode passes. Spec §4 updated (settles the §2.4/§4 wording). Smoke-tested
with a forced gate failure (seed skipped, flag raised). Still NOT submitted.
