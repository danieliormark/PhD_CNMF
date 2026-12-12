# Stage 3 — analysis at K 4


**Table 1 — 3a and D-d: approach 2 vs approach 1.** *Setting*: the arm both approaches are fitted at. *S₁, S₂*: semantic held-out existence score S (C2), mean over groups of the mean over seeds. *Δ ± SE*: S₂ − S₁, mean ± SE over the hold-out groups. *δ*: 10 % of the mean of both approaches' gains (O1). *% of gain*: Δ as a share of that mean gain. *Class*: at δ (C4), with the classes at 5 % / 20 % of the gain. *Drop, p*: membership drop (W̄ − C̄)/W̄ of Track A on articles and its permutation p (C6). *Changed*: p < 0.05 and drop ≥ 5 %. *Reading*: spec Table 2.

| Setting | S₁ | S₂ | Δ ± SE | δ | % of gain | Class (5 % / 20 %) | Drop | p | Changed | Reading |
|---|---|---|---|---|---|---|---|---|---|---|
| J2 (3a) | 0.1271 | 0.1258 | -0.0013 ± 0.0004 | 0.0028 | -4.6 % | equivalent (inconclusive / equivalent) | +0.129 | 0.0001 | True | report both; M3 (text check deferred) informs the owner's choice of which leads |
| J2_s065 (D-d) | 0.1235 | 0.1155 | -0.0079 ± 0.0009 | 0.0021 | -37.8 % | approach 1 better (approach 1 better / approach 1 better) | +0.243 | 0.0001 | True | lead with approach 1; the other as robustness |
| J1_s065 (D-d) | 0.1231 | 0.1125 | -0.0106 ± 0.0009 | 0.0019 | -55.3 % | approach 1 better (approach 1 better / approach 1 better) | +0.286 | 0.0001 | True | lead with approach 1; the other as robustness |

**Table 2 — 3a M3: coverage per facet, approach 2 − approach 1.** *Covered share*: share of the facet's entities with coverage ≥ 0.5 averaged over the group's seeds (RL-345), in each approach's own fits, mean over groups. *Δ covered ± SE*: approach 2 − approach 1, mean ± SE over groups. *Placed share*: the replaced placed rule, reported. *Δ coverage*: mean over entities of the difference in mean coverage, ± SE over groups. *Bands*: the same per tie-count band of the relations both approaches share (O9); organisations have no shared relation.

| Facet | Covered 1 | Covered 2 | Δ covered ± SE | Placed 1 / 2 | Δ coverage ± SE | Δ coverage by band (1 / 2–3 / 4–7 / 8+) |
|---|---|---|---|---|---|---|
| article | 1.000 | 1.000 | +0.000 ± 0.000 | 0.734 / 0.637 | +0.006 ± 0.000 | — / +0.076 / +0.033 / -0.001 |
| child | 1.000 | 1.000 | +0.000 ± 0.000 | 0.779 / 0.773 | +0.002 ± 0.000 | — / +0.002 / -0.001 / -0.004 |
| journal | 1.000 | 1.000 | +0.000 ± 0.000 | 0.822 / 0.750 | +0.019 ± 0.003 | +0.032 / +0.003 / -0.000 / -0.001 |
| organisation | 1.000 | 0.999 | -0.000 ± 0.000 | 0.980 / 0.688 | -0.017 ± 0.004 | — |
| parent | 1.000 | 1.000 | +0.000 ± 0.000 | 0.483 / 0.481 | +0.000 ± 0.000 | +0.000 / -0.000 / +0.000 / +0.000 |

**Table 3 — 3a M4: authors' memberships.** *Persons*: authors with ≥ 2 articles (median over groups). Agreement = 1 − JS distance, mean over persons and fit pairs, then mean ± SE over groups. *Cross*: approach-1 fitted membership vs the tie-weighted mean of approach 2's article memberships (O8); *unweighted* beside. *Chance*: the same with the derived memberships shuffled over persons. *Within 1*: approach-1 fitted vs derived from approach 1's own articles (yardstick 1). *Seed pairs*: approach-1 fitted memberships across seed pairs (yardstick 2).

| Persons | Cross | Cross unweighted | Chance | Within 1 | Seed pairs | Cross − seed pairs |
|---|---|---|---|---|---|---|
| 793 | 0.694 ± 0.003 | 0.693 ± 0.003 | 0.395 ± 0.001 | 0.821 ± 0.002 | 0.755 ± 0.004 | -0.061 ± 0.003 |

**Table 4 — 3b: A1 criteria (spec Table 3), A1 − A0 per approach.** *Reading*: the quantity compared. *A0*: the reference's mean over groups. *Δ ± SE*: A1 − A0, mean ± SE over groups (B3: extra two-domain communities per fit). *Margin*: 10 % of A0's value (B3: 0.2 communities per fit). *Bound*: B1 the 95 % lower bound; B2, B4 the one-sided 5 % lower bound Δ̄ − t SE; B3 the permutation p. *Holds*: the criterion's verdict (B1 (a) and (b) both shown, O3). *Beside*: equivalence / better beyond the margin (B2, B4).

| Approach | Criterion | Reading | A0 | Δ ± SE | Margin | Bound / p | Holds | Beside |
|---|---|---|---|---|---|---|---|---|
| 1 | B1 (a) | c_cp | 0.0763 | +0.0054 ± 0.0001 | 0.0076 | +0.0052 | False | — |
| 1 | B1 (b) | c_cp | ″ | ″ | 0 | +0.0052 | True | — |
| 1 | B2 | c_ca | 0.0909 | -0.0242 ± 0.0005 | 0.0091 | -0.0252 | False | False / False |
| 1 | B3 | two-domain communities | 4.00 | +0.00 ± 0.00 | 0.2 | p 1.0000 | True | continuous +0.0063 ± 0.0011 |
| 1 | B4 | S | 0.1271 | +0.0013 ± 0.0006 | 0.0029 | +0.0002 | True | True / False |
| 1 | **verdict** | | | | | | with B1 (a): not met: B1a, B2; with B1 (b): not met: B2 | failing: B1a, B2; B1 readings disagree: True |
| 2 | B1 (a) | c_cp | 0.0766 | +0.0057 ± 0.0001 | 0.0077 | +0.0055 | False | — |
| 2 | B1 (b) | c_cp | ″ | ″ | 0 | +0.0055 | True | — |
| 2 | B2 | c_ca | 0.0885 | -0.0271 ± 0.0004 | 0.0088 | -0.0278 | False | False / False |
| 2 | B3 | two-domain communities | 4.00 | +0.00 ± 0.00 | 0.2 | p 1.0000 | True | continuous +0.0126 ± 0.0023 |
| 2 | B4 | S | 0.1258 | +0.0007 ± 0.0006 | 0.0027 | -0.0003 | True | True / False |
| 2 | **verdict** | | | | | | with B1 (a): not met: B1a, B2; with B1 (b): not met: B2 | failing: B1a, B2; B1 readings disagree: True |

**Table 5 — 3c: approach 2 with (W) and without (N) article×article.** *Reading*: the quantity. *N, W*: means over groups. *Δ ± SE*: W − N, mean ± SE over groups. *Margin*: 10 % of N's gain (M1) or of N's value; 0.2 per fit (team-shaped). *Verdict*: M1 class (L2.4); M2 'changed' (C6); team-shaped 'W has more' (C7, p beside).

| Reading | N | W | Δ ± SE | Margin | Verdict |
|---|---|---|---|---|---|
| S (M1) | 0.1277 | 0.1258 | -0.0018 ± 0.0005 | 0.0029 | redundant |
| article×affiliation gain | 0.0005 | 0.0025 | +0.0020 ± 0.0004 | 0.0001 | adds information (reported) |
| memberships (M2) | — | — | drop +0.096 | 5 % | changed True (p 0.0001) |
| team-shaped per fit (M3) | 0.00 | 0.00 | +0.00 ± 0.00 | 0.2 | more False (p 1.0000) |
| c of article×article in W | — | -0.1799 ± 0.0006 | — | — | reported |

Action (spec Table 4): keep; reported as redundant


**Table 6 — 3d: semantic share 0.65 (flags only).** *Contrast*: arm vs reference. *Δ ± SE*: S(arm) − S(reference), mean ± SE over groups. *δ*: 10 % of the reference's gain. *Class*: L2.4 names. *M2*: drop and 'changed' (C6). *Journal-shaped*: extra journal-shaped communities per fit and 'more' (C7). *Flags*: what goes to the owner (spec Table 5).

| Approach | Contrast | Δ ± SE | δ | Class | M2 drop / changed | Journal-shaped Δ̄ / more | Flags |
|---|---|---|---|---|---|---|---|
| 1 | D-a: J2_s065 vs J2 | -0.0037 ± 0.0006 | 0.0029 | misleads | +0.229 / True | +0.94 / True | misleads, memberships changed, more journal-shaped |
| 1 | D-b: J1_s065 vs J1 | -0.0031 ± 0.0004 | 0.0028 | misleads | +0.073 / True | — / None | misleads, memberships changed |
| 1 | D-c: J2_s065 vs J1_s065 | +0.0003 ± 0.0005 | 0.0025 | redundant | +0.306 / True | +0.94 / True | journal problem at 0.65 but not at W1 |
| 1 | D-c at W1: J2 vs J1 | +0.0009 ± 0.0003 | 0.0028 | redundant | +0.060 / True | +0.00 / False | — |
| 2 | D-a: J2_s065 vs J2 | -0.0103 ± 0.0010 | 0.0027 | misleads | +0.266 / True | +0.70 / True | misleads, memberships changed, more journal-shaped |
| 2 | D-b: J1_s065 vs J1 | -0.0121 ± 0.0008 | 0.0026 | misleads | +0.218 / True | — / None | misleads, memberships changed |
| 2 | D-c: J2_s065 vs J1_s065 | +0.0030 ± 0.0005 | 0.0014 | adds information | +0.232 / True | +0.70 / True | journal problem at 0.65 but not at W1 |
| 2 | D-c at W1: J2 vs J1 | +0.0013 ± 0.0006 | 0.0026 | redundant | +0.085 / True | +0.00 / False | — |
| 1 vs 2 | D-d at J2_s065 | -0.0079 ± 0.0009 | 0.0021 | approach 1 better | +0.243 / True | — | M1 class differs from 3a |
| 1 vs 2 | D-d at J1_s065 | -0.0106 ± 0.0009 | 0.0019 | approach 1 better | +0.286 / True | — | M1 class differs from 3a |

**Table 7 — Stability gate per arm (C10).** *Fails*: the arm fails the counting rule at 0.2. *Failures per group*: seeds failing the gate in each hold-out group. *Track A adjusted*: chance-adjusted Track A within the arm, mean ± SE over groups.

| Approach | Arm | Fails | Failures per group | Track A adjusted |
|---|---|---|---|---|
| 1 | J2 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.651 ± 0.005 |
| 1 | J2_A1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.645 ± 0.006 |
| 1 | J2_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.621 ± 0.006 |
| 1 | J1_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.626 ± 0.004 |
| 1 | J1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.655 ± 0.004 |
| 2 | J2 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.687 ± 0.004 |
| 2 | J2_A1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.676 ± 0.006 |
| 2 | J2_N | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.690 ± 0.003 |
| 2 | J2_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.617 ± 0.005 |
| 2 | J1_s065 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.622 ± 0.005 |
| 2 | J1 | False | [0, 0, 0, 0, 0, 0, 0, 0, 0, 0] | 0.684 ± 0.005 |
