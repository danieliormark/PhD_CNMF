# Stage 3 — analysis at K 6


**Table 1 — 3a and D-d: approach 2 vs approach 1.** *Setting*: the arm both approaches are fitted at. *S₁, S₂*: semantic held-out existence score S (C2), mean over groups of the mean over seeds. *Δ ± SE*: S₂ − S₁, mean ± SE over the hold-out groups. *δ*: 10 % of the mean of both approaches' gains (O1). *% of gain*: Δ as a share of that mean gain. *Class*: at δ (C4), with the classes at 5 % / 20 % of the gain. *Drop, p*: membership drop (W̄ − C̄)/W̄ of Track A on articles and its permutation p (C6). *Changed*: p < 0.05 and drop ≥ 5 %. *Reading*: spec Table 2.

| Setting | S₁ | S₂ | Δ ± SE | δ | % of gain | Class (5 % / 20 %) | Drop | p | Changed | Reading |
|---|---|---|---|---|---|---|---|---|---|---|
| J2 (3a) | 0.1296 | 0.1278 | -0.0018 ± 0.0009 | 0.0030 | -6.0 % | inconclusive (inconclusive / equivalent) | +0.106 | 0.0001 | True | report both, no ranking |
| J2_s065 (D-d) | 0.1277 | 0.1215 | -0.0062 ± 0.0010 | 0.0026 | -23.9 % | approach 1 better (approach 1 better / approach 1 better) | +0.223 | 0.0001 | True | lead with approach 1; the other as robustness |
| J1_s065 (D-d) | 0.1260 | 0.1177 | -0.0083 ± 0.0008 | 0.0023 | -35.4 % | approach 1 better (approach 1 better / approach 1 better) | +0.239 | 0.0001 | True | lead with approach 1; the other as robustness |

**Table 2 — 3a M3: coverage per facet, approach 2 − approach 1.** *Covered share*: share of the facet's entities with coverage ≥ 0.5 averaged over the group's seeds (RL-345), in each approach's own fits, mean over groups. *Δ covered ± SE*: approach 2 − approach 1, mean ± SE over groups. *Placed share*: the replaced placed rule, reported. *Δ coverage*: mean over entities of the difference in mean coverage, ± SE over groups. *Bands*: the same per tie-count band of the relations both approaches share (O9); organisations have no shared relation.

| Facet | Covered 1 | Covered 2 | Δ covered ± SE | Placed 1 / 2 | Δ coverage ± SE | Δ coverage by band (1 / 2–3 / 4–7 / 8+) |
|---|---|---|---|---|---|---|
| article | 1.000 | 1.000 | +0.000 ± 0.000 | 0.728 / 0.655 | +0.011 ± 0.000 | — / +0.135 / +0.063 / -0.002 |
| child | 1.000 | 1.000 | +0.000 ± 0.000 | 0.833 / 0.830 | -0.000 ± 0.000 | — / -0.000 / -0.001 / -0.004 |
| journal | 1.000 | 1.000 | +0.000 ± 0.000 | 0.935 / 0.906 | +0.059 ± 0.003 | +0.101 / +0.012 / +0.003 / -0.002 |
| organisation | 0.996 | 1.000 | +0.004 ± 0.000 | 0.968 / 0.778 | +0.041 ± 0.007 | — |
| parent | 1.000 | 1.000 | +0.000 ± 0.000 | 0.519 / 0.506 | -0.001 ± 0.000 | -0.000 / -0.000 / -0.001 / -0.001 |

**Table 3 — 3a M4: authors' memberships.** *Persons*: authors with ≥ 2 articles (median over groups). Agreement = 1 − JS distance, mean over persons and fit pairs, then mean ± SE over groups. *Cross*: approach-1 fitted membership vs the tie-weighted mean of approach 2's article memberships (O8); *unweighted* beside. *Chance*: the same with the derived memberships shuffled over persons. *Within 1*: approach-1 fitted vs derived from approach 1's own articles (yardstick 1). *Seed pairs*: approach-1 fitted memberships across seed pairs (yardstick 2).

| Persons | Cross | Cross unweighted | Chance | Within 1 | Seed pairs | Cross − seed pairs |
|---|---|---|---|---|---|---|
| 793 | 0.600 ± 0.006 | 0.600 ± 0.006 | 0.323 ± 0.001 | 0.800 ± 0.002 | 0.663 ± 0.007 | -0.063 ± 0.005 |

**Table 4 — 3b: A1 criteria (spec Table 3), A1 − A0 per approach.** *Reading*: the quantity compared. *A0*: the reference's mean over groups. *Δ ± SE*: A1 − A0, mean ± SE over groups (B3: extra two-domain communities per fit). *Margin*: 10 % of A0's value (B3: 0.2 communities per fit). *Bound*: B1 the 95 % lower bound; B2, B4 the one-sided 5 % lower bound Δ̄ − t SE; B3 the permutation p. *Holds*: the criterion's verdict (B1 (a) and (b) both shown, O3). *Beside*: equivalence / better beyond the margin (B2, B4).

| Approach | Criterion | Reading | A0 | Δ ± SE | Margin | Bound / p | Holds | Beside |
|---|---|---|---|---|---|---|---|---|
| 1 | B1 (a) | c_cp | 0.1030 | +0.0060 ± 0.0001 | 0.0103 | +0.0057 | False | — |
| 1 | B1 (b) | c_cp | ″ | ″ | 0 | +0.0057 | True | — |
| 1 | B2 | c_ca | 0.1275 | -0.0310 ± 0.0002 | 0.0127 | -0.0314 | False | False / False |
| 1 | B3 | two-domain communities | 6.00 | +0.00 ± 0.00 | 0.2 | p 1.0000 | True | continuous -0.0047 ± 0.0012 |
| 1 | B4 | S | 0.1296 | +0.0026 ± 0.0005 | 0.0031 | +0.0017 | True | False / False |
| 1 | **verdict** | | | | | | with B1 (a): not met: B1a, B2; with B1 (b): not met: B2 | failing: B1a, B2; B1 readings disagree: True |
| 2 | B1 (a) | c_cp | 0.1036 | +0.0056 ± 0.0001 | 0.0104 | +0.0054 | False | — |
| 2 | B1 (b) | c_cp | ″ | ″ | 0 | +0.0054 | True | — |
| 2 | B2 | c_ca | 0.1254 | -0.0364 ± 0.0004 | 0.0125 | -0.0370 | False | False / False |
| 2 | B3 | two-domain communities | 6.00 | +0.00 ± 0.00 | 0.2 | p 1.0000 | True | continuous -0.0152 ± 0.0037 |
| 2 | B4 | S | 0.1278 | +0.0017 ± 0.0008 | 0.0029 | +0.0003 | True | False / False |
| 2 | **verdict** | | | | | | with B1 (a): not met: B1a, B2; with B1 (b): not met: B2 | failing: B1a, B2; B1 readings disagree: True |

**Table 5 — 3c: approach 2 with (W) and without (N) article×article.** *Reading*: the quantity. *N, W*: means over groups. *Δ ± SE*: W − N, mean ± SE over groups. *Margin*: 10 % of N's gain (M1) or of N's value; 0.2 per fit (team-shaped). *Verdict*: M1 class (L2.4); M2 'changed' (C6); team-shaped 'W has more' (C7, p beside).

| Reading | N | W | Δ ± SE | Margin | Verdict |
|---|---|---|---|---|---|
| S (M1) | 0.1281 | 0.1278 | -0.0003 ± 0.0009 | 0.0030 | redundant |
| article×affiliation gain | 0.0016 | 0.0040 | +0.0024 ± 0.0003 | 0.0002 | adds information (reported) |
| memberships (M2) | — | — | drop +0.090 | 5 % | changed True (p 0.0001) |
| team-shaped per fit (M3) | 0.00 | 0.00 | +0.00 ± 0.00 | 0.2 | more False (p 1.0000) |
| c of article×article in W | — | -0.1213 ± 0.0010 | — | — | reported |

Action (spec Table 4): keep; reported as redundant


**Table 6 — 3d: semantic share 0.65 (flags only).** *Contrast*: arm vs reference. *Δ ± SE*: S(arm) − S(reference), mean ± SE over groups. *δ*: 10 % of the reference's gain. *Class*: L2.4 names. *M2*: drop and 'changed' (C6). *Journal-shaped*: extra journal-shaped communities per fit and 'more' (C7). *Flags*: what goes to the owner (spec Table 5).

| Approach | Contrast | Δ ± SE | δ | Class | M2 drop / changed | Journal-shaped Δ̄ / more | Flags |
|---|---|---|---|---|---|---|---|
| 1 | D-a: J2_s065 vs J2 | -0.0019 ± 0.0008 | 0.0031 | inconclusive | +0.232 / True | +1.02 / True | memberships changed, more journal-shaped |
| 1 | D-b: J1_s065 vs J1 | -0.0016 ± 0.0003 | 0.0029 | redundant | +0.044 / False | — / None | — |
| 1 | D-c: J2_s065 vs J1_s065 | +0.0017 ± 0.0007 | 0.0027 | inconclusive | +0.315 / True | +1.02 / True | journal problem at 0.65 but not at W1 |
| 1 | D-c at W1: J2 vs J1 | +0.0019 ± 0.0008 | 0.0029 | inconclusive | +0.046 / False | +0.00 / False | — |
| 2 | D-a: J2_s065 vs J2 | -0.0063 ± 0.0007 | 0.0029 | misleads | +0.220 / True | +0.82 / True | misleads, memberships changed, more journal-shaped |
| 2 | D-b: J1_s065 vs J1 | -0.0088 ± 0.0010 | 0.0028 | misleads | +0.152 / True | — / None | misleads, memberships changed |
| 2 | D-c: J2_s065 vs J1_s065 | +0.0037 ± 0.0006 | 0.0019 | adds information | +0.219 / True | +0.82 / True | journal problem at 0.65 but not at W1 |
| 2 | D-c at W1: J2 vs J1 | +0.0013 ± 0.0007 | 0.0028 | redundant | +0.062 / True | +0.00 / False | — |
| 1 vs 2 | D-d at J2_s065 | -0.0062 ± 0.0010 | 0.0026 | approach 1 better | +0.223 / True | — | M1 class differs from 3a |
| 1 vs 2 | D-d at J1_s065 | -0.0083 ± 0.0008 | 0.0023 | approach 1 better | +0.239 / True | — | M1 class differs from 3a |

**Table 7 — Stability gate per arm (C10).** *Fails*: the arm fails the counting rule at 0.2. *Failures per group*: seeds failing the gate in each hold-out group. *Track A adjusted*: chance-adjusted Track A within the arm, mean ± SE over groups.

| Approach | Arm | Fails | Failures per group | Track A adjusted |
|---|---|---|---|---|
| 1 | J2 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.557 ± 0.011 |
| 1 | J2_A1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.569 ± 0.011 |
| 1 | J2_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.543 ± 0.012 |
| 1 | J1_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.534 ± 0.011 |
| 1 | J1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.549 ± 0.012 |
| 2 | J2 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.556 ± 0.013 |
| 2 | J2_A1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.570 ± 0.012 |
| 2 | J2_N | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.547 ± 0.016 |
| 2 | J2_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.525 ± 0.010 |
| 2 | J1_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.528 ± 0.011 |
| 2 | J1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.565 ± 0.012 |
