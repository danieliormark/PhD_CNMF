# Rolling notes — where to resume

> **Rule (owner, 2026-10-19):** whenever the owner says they want to compact the dialogue, this file is updated
> *before* compacting: the "Latest output" section is replaced by the assistant's latest substantive reply (verbatim),
> and "State" by a short pointer to where work stands and what is waiting for the owner. Then commit and push.
> Older contents are not kept here (git history has them); the durable record stays in the design docs, RUN_LOG and
> CORPUS_STATISTICS.


## State (2026-12-08, ticket 107 M1 — planted bridges approach 2 READ with AP (RL-520, corrected RL-521); approach-1 arm running)

* **Decided (owner):** K₁ = K₂ = 4, K 6 reserve (RL-482); stage 4 = 100 seeds per approach at K 4 (RL-501); agenda
  points (1)–(2) DONE (RL-504). **Triangulation parsimonious** (owner): only short math-claim chains. Community = latent
  dimension (RL-515). Approach-1 bridges arm approved (RL-518). **AP within tie-count bands (+ chance) is the primary
  separation measure for entity readings too (owner challenge RL-521; E11); AUC beside only.**
* **Proposal 3 (planted bridges), approach 2 (RL-520 + RL-521 corrections):** articles — AP 0.72 / 0.97 (chance 0.10),
  clean under article×affiliation / article×journal links only (article×article ρ 0.1–0.3 and child×article lower AP);
  journals / organisations — mixed entity vs link not separable (AP at / below chance at ρ ≥ 0.3; homogeneity reading
  responds to links only); children / organisations weak (AP 0.24–0.57), children good only from 21 tie cells; arm B —
  AP −0.19 in 10 / 10 worlds, link absorbed 20 / 20 into unmixed articles. Proposed, not decided: method-note points;
  R3 (proposal 2) triggered (articles, children), design first. RL-520 reply (Tables 1–6) is in git history; RL-521
  replaces its Tables 1, 2, 4 and the AUC rows of 5 by Tables 7–10.
* **Approach-1 arm** (stage `planted_bridges_a1`): 16 / 60 finished at 02:30 (tasks 0–1; tasks 2–7 no log yet). Readings
  when complete (AP primary): adapt `fit/planted_bridges_readings.py` (DEG approach 1; author / organisation; references =
  the arm's own no-link / link worlds). Optional author×affiliation link worlds (10) offered, not included.
* **Explanation file** `plans/ticket107_layer2/link_vs_mixed_loadings_explained.md`: revised after the owner's questions (RL-522: Key terms incl. mixing; tie-formula source; s_r removed, also from GLOSSARY; RL-523: general-K formula with K = 3 example). The owner then wants to re-examine the planted-bridges report (RL-520/521).
* **s_r / planted-truth scale audit (RL-523):** stored truth (`make_world`) is half the data's scale in article×article and z / fro in article×journal → readers' true article shares off (fits unaffected). AP readings stand (R1 article +0.008, < 1 SE); **smallest joint matched cosine +0.13 to +0.21** → "community lost" counts (planted off-diagonal 79 / 1,005, 36 in [0.30, 0.50); RL-503, RL-512, RL-520/521 R2 / R4) not yet re-checked. **Awaiting owner:** F1 helper `truth_on_data_scale`, F2 re-runs (bridges readings ≈ 20 min / 12 cores — my background attempt was blocked by the permission check; planted off-diagonal readings 1,005 fits), F3 symbol s_cal.
* **Other open items:** method-note wording (owner); whether the RL-504 readings enter the method note; penalty question;
  stage-3 analysis (owner submits `stage3_analysis.sh 4` / `6`); D1 re-check; mode-detection procedure for stage 4; loss
  re-check at K 4.
* **Standing rules:** OpenAlex key only as an environment variable, never in files; author data stay on RDS; no long
  scripts or agents without permission; owner submits CSF runs; spell out matrix objects (owner's matrix algebra limited).

## Latest output (2026-12-08, reply to "1. ... a more general way to formulate it ... any K number of communities ... 2. ... check that we do not have misuse of sr 3. ok"; RL-523)

### 1. The general formula for K dimensions

Yes. The K = 2 formula is a special case, and the general form sums over all pairs of dimensions. For relation r, between entity i at the row end (facet a) and entity j at the column end (facet b):

$$\hat x^{(r)}_{ij} = \sum_{k=1}^{K}\sum_{l=1}^{K} U^{(a)}_{ik}\, Z^{(r)}_{kl}\, U^{(b)}_{jl}$$

- K: the number of dimensions (K = 4 in the trial). k numbers the dimension at the row end and l the dimension at the column end, each from 1 to K.
- U^(a)_ik: entity i's loading on dimension k (row i, column k of facet a's factor matrix U^(a)). U^(b)_jl: entity j's loading on dimension l.
- Z^(r)_kl: the cell in row k, column l of relation r's core matrix Z^(r) (K rows, K columns).
- Σ_{k=1}^{K}: "add up over k = 1, 2, …, K". The two sums together run over all K × K pairs (k, l).

**In words:** for each dimension k of the row entity i, and for each dimension l of the column entity j:
1. take i's loading on k;
2. take the core-matrix cell (k, l) of relation r;
3. take j's loading on l;
4. multiply the three numbers.

Then add all K × K products.
- The K pairs with k = l use the within-dimension (diagonal) cells of the core matrix.
- The other K × K − K pairs use its off-diagonal cells, the community links. With K = 4 that is 4 diagonal and 12 off-diagonal products.
- With K = 2, writing A = 1 and B = 2, you get exactly the four products of the file (u_A = U^(a)_i1, v_B = U^(b)_j2, Z_AB = Z^(r)_12, and so on).

**Two special cases:**
- **No community links** (all off-diagonal cells 0): only the K diagonal pairs remain, x̂_ij = Σ_k U^(a)_ik Z^(r)_kk U^(b)_jk. The trial's fitted core matrices behave like this in practice: the off-diagonal share of the rebuilt tie weight is 0.000 (RL-481).
- **Article × article:** both ends are articles, so both loadings come from the same factor matrix.

**How the code groups it** (`cell_values`):
1. Multiply i's loading row by the core matrix, which gives K numbers, number l = Σ_k U^(a)_ik Z^(r)_kl.
2. Multiply number l by j's loading on l, and add over l.

**Example with K = 3.**
- Article i = (0.6, 0.3, 0.1), journal j = (0.5, 0.2, 0.3).
- Core matrix Z = [[1, 0.2, 0], [0, 1, 0], [0, 0.1, 1]] (row k, column l).

The nine products, grouped by k:
- k = 1: 0.6 × 1 × 0.5 = 0.30; 0.6 × 0.2 × 0.2 = 0.024; 0.6 × 0 × 0.3 = 0
- k = 2: 0.3 × 0 × 0.5 = 0; 0.3 × 1 × 0.2 = 0.06; 0.3 × 0 × 0.3 = 0
- k = 3: 0.1 × 0 × 0.5 = 0; 0.1 × 0.1 × 0.2 = 0.002; 0.1 × 1 × 0.3 = 0.03

The total is 0.416:
- 0.39 comes from the diagonal cells;
- 0.026 (6 %) comes from the two community links Z_12 and Z_32.

The code's two steps give the same number: (0.6, 0.3, 0.1) × Z = (0.6, 0.43, 0.1), then 0.6 × 0.5 + 0.43 × 0.2 + 0.1 × 0.3 = 0.416.

I added this to the explanation file (Part 1, point 3, after the K = 2 example), with a revision note.

### 2. Audit of s_r and of the planted truth's scale

**Terms used below.**
- **x_ij** (in a planted world) = Σ_k Σ_l U_ik Z_kl U_jl, computed from the planted loadings and core matrix.
- **fro:** the Frobenius norm of a relation's visible tie values (the square root of the sum of their squares). Each relation's data are divided by it before fitting.
- **Stored truth Z_true:** the planted core matrices saved with every planted-world fit (`truth_Z.npz`). The readings compute the planted (true) memberships from them.
- **Weighted membership share p_ik** (GLOSSARY term 14): entity i's loading on k times the column weight of k, divided by the entity's row total. The column weight of dimension k on a facet adds up contributions from all relations of that facet, through their core matrices. So the scales of different relations' core matrices matter relative to each other.
- **Per-facet matching:** fitted dimensions are matched to planted ones separately for each facet, with each column scaled to length 1. This is used for the partner shares, the AP readings and the community-link readings.
- **Joint matched cosine:** one matching for all facets at once. Each dimension's weighted columns of all facets are stacked into one long column. For each planted dimension, it is the cosine between that column and its matched fitted column.
- **"Community lost":** the smallest joint matched cosine is below 0.5.

**What I checked.**
- Text: every mention of s_r and of the truth's scale in the design doc, RUN_LOG, GLOSSARY, D1 preregistration, explanation file and ROLLING_NOTES.
- Code:
  - the world generator (`make_world`, `sample_counts`, `sample_journal`, `relation_data`);
  - the code-check worlds (`worlds.code_check_world`);
  - every reader of the stored truth (11 files).

**Table 1. Where s_r or the truth's scale appears.** Columns: place; what it says; status.

| Place | What it says | Status |
|---|---|---|
| Fitted-model definitions: GLOSSARY term 2, "Community (latent dimension) k", explanation file | no s_r since RL-522 | correct |
| D1 texts: design doc (D1 entry), RUN_LOG lines 5182 and 5349, D1 preregistration line 329, `d1_analysis.py`, `d1m3_kl_check.py` | s_r = realised share of relation r = w_r ΔL_r ÷ Σ_q w_q ΔL_q | a different quantity with the same symbol, used consistently within D1: a symbol clash, not a misuse |
| World formula: design doc entry of 2026-12-04 and RUN_LOG RL-487 | E[x_ij] = s_r x_ij for every relation | correct for parent × child, child × article and article × affiliation only; wrong for article × article and article × journal (below). Dated correction notes added |
| RL-522 records: GLOSSARY term 2 note, design doc, RUN_LOG, my last reply | "stored truth Z_true = Z × s / fro" | describes the code correctly, but for two relations the code's truth is not on the data's scale. Notes added |
| Code comment in the `planted_offdiag.py` header | "Truth on the data's normalised scale" | wrong for the same two relations; left unchanged until you decide on fix F1 |

**The two relations.**
- **Article × article.** Ties are drawn as unordered pairs, and both orders of a pair come from the same events. So the expected value of cell (i, j) is s × (x_ij + x_ji). The planted core matrices are symmetric (diagonal truth, planted links set in both directions), so this equals 2 s x_ij. The stored truth keeps s x_ij / fro, which is **half the data's scale**.
- **Article × journal.** There is no s. Each observed article gets exactly one journal, drawn with probability P(j | i) = x_ij ÷ Σ_j' x_ij', so the expected cell is P(j | i) / fro. The stored truth keeps z / fro: the code says "scale only". This equals the expected cell times the article's row total.
  - In world 1, the stored ÷ source-fit diagonal cells are 0.022 for this relation.
  - For comparison, they are 1.12–1.16 for the three correct relations and 0.74 for article × article.

**Why this matters, and where it does not.**
- Only the readers are affected, not the fits. A fit learns its core matrices from the data, which carry the right scale.
- In the truth, a wrong scale for one relation changes the true shares of every facet in that relation, unless the facet has no other relation (then a common factor cancels). So only the articles' true shares are off.
- Not affected:
  - the planting of bridges: it uses the source fit's core matrices, and the bridges' true partner shares come out as planned;
  - per-facet matching: scaling each column to length 1 removes the column weights;
  - the true link shares: computed from the planted core matrix directly;
  - the code-check worlds: every cell is drawn independently, so their truth is exact;
  - the true shares of children, journals and organisations: identical (Jaccard 1.000 in all 80 fits).

**Table 2. Effect of putting the stored truth on the data's scale.**
- Rows 1–3: the 80 approach-2 no-link bridge fits (4 facets × 2 bridge shares m × 10 worlds).
- Rows 4–6: the 20 article-bridge fits among them.
- Corrected truth:
  - article × article core matrix × 2;
  - article × journal core matrix ÷ (fro × mean row total of U Z_true Uᵀ). This is an approximation: the real journal truth divides each article's row by its own total, which cannot be written as U Z Uᵀ.
- Columns: reading; value under the stored truth; under the corrected truth; difference; noise yardstick.

| Reading | Stored | Corrected | Difference | Yardstick |
|---|---|---|---|---|
| 1. True partner share of the planted article bridges, median over worlds, m 0.25 / 0.5 | 0.236 / 0.481 | 0.249 / 0.499 | +0.013 / +0.018 | planned 0.250 / 0.500 |
| 2. Largest change in any article's true share: 99th percentile over articles, median over fits (maximum over fits) | — | — | 0.072 (0.103) | — |
| 3. Unmixed articles (true main share ≥ 0.9, ≥ 2 ties): number, median over fits; overlap of the two sets | 1,569 | 1,561 | Jaccard median 0.984, min 0.976 | — |
| 4. R1 article AP (bridges vs unmixed articles, within tie-count bands), m 0.25, median over 10 worlds | 0.723 | 0.737 | paired mean +0.008 (−0.004 to +0.024) | SE over worlds 0.012 (SD 0.037); chance 0.100 / 0.101 |
| 5. The same, m 0.5 | 0.971 | 0.972 | paired mean 0.000 (−0.009 to +0.004) | SE 0.006 (SD 0.020) |
| 6. Smallest joint matched cosine, median, m 0.25 / 0.5 | 0.746 / 0.743 | 0.904 / 0.904 | +0.13 to +0.21, higher in all 20 fits | SD over worlds about 0.02 |

**Reading Table 2.**
- The AP conclusions of RL-521 stand. Row 4 rises by less than one standard error, and row 5 does not move.
- The joint matched cosine is strongly affected. The stored truth makes every fit look further from the truth than it is, by about 0.16. That is eight times its spread over worlds.

**Records that rest on the joint matched cosine (not yet re-checked):**
- **Planted off-diagonal readings:** RL-503, RL-512 and its amendment, and the ρ 0.6 reading that "the drop comes from planted communities lost".
  - 79 of 1,005 fits are "community lost".
  - 36 of them have a smallest cosine between 0.30 and 0.50 and could leave that class with a rise of about 0.16.
  - 43 are below 0.30.
  - The rise was measured only in no-link worlds, where no community is lost. How it behaves when a fitted dimension is really missing is not measured.
- **Planted-bridges readings (RL-520/521):** the R2 "communities lost" counts (child × article ρ 0.3: 1, ρ 0.6: 7; parent × child ρ 0.3: 1, ρ 0.6: 2) and the R4 classes (kept in core 1, absorbed 9, lost 0).
- **Truth-started fits:** they started from the stored truth, so two of their five core matrices started off-scale. This concerns only their start. I have not checked whether any reading uses those start values.

**Proposed fixes (not decided).**
- **F1, code.** Add one helper, `truth_on_data_scale`, in `fit/planted_offdiag.py`:
  - Before: Z_true = z s / fro (journal: z / fro).
  - After: article × article (z + zᵀ) s / fro; article × journal z / (fro × mean row total); the other relations unchanged.
  - `make_world` would store the corrected truth for new worlds, and the readers would apply the helper to the saved `truth_Z.npz` of past fits.
  - No refits are needed.
  - Cost: the journal part is an approximation. Check: repeat Table 2 with the median instead of the mean row total. If rows 4–6 move by less than their yardstick, the approximation is harmless.
- **F2, re-run the readings that use true article shares or the joint cosine,** then amend RL-503, RL-512, RL-520 and RL-521 where class counts change:
  - `planted_bridges_readings` (420 fits, about 20 minutes on 12 cores). I tried to start it for this audit, but the session's permission check blocked it, so it needs your go-ahead.
  - The planted off-diagonal readings (1,005 fits). These regenerate every world, so they take longer; the time is not measured.
- **F3, symbol.** Keep s_r for D1's realised share, since it is in the preregistration. In new text, write the planted world's calibration factor as s_cal ("calibration scale"). Old records stay as they are.

Your re-examination of the planted-bridges report can rely on the AP readings now. The "communities lost" counts in R2 and R4 should wait for F2.

### 3. "ok"

Noted; nothing further on the mixing definitions.

### Records

Recorded as RL-523 (design doc, RUN_LOG, ROLLING_NOTES), then committed and pushed.
- Text changes:
  - the general-K paragraph in the explanation file;
  - dated correction notes at the world formula (design doc 2026-12-04 entry, RUN_LOG RL-487) and at the RL-522 statements of Z_true (GLOSSARY term 2, design doc, RUN_LOG).
- Code unchanged.
- Scratch scripts:
  - /tmp/claude-766719/s/730757839602/scratchpad/scale_check.py
  - /tmp/claude-766719/s/730757839602/scratchpad/r1_article_corrected.py

Shall I apply fix F1 (the truth-scale helper in planted_offdiag.py and its use in the readers) and then run the two readings re-runs of F2 (planted-bridges readings, about 20 minutes on 12 cores; planted off-diagonal readings, longer)?

## Owner questions in progress (2026-11-27, W4 follow-up; RL-413–418) — address one at a time

Owner: "Each of these points may require large cognitive efforts from you. Therefore, you can register them to rolling
notes and address one by one."
1. **Three units for the tie-weighted W4 reading** (owner: "I'd actually consider making analysis with all 3 units"):
   (a) article pairs weighted by co-author tie value; (b) article level — each article's tie-weighted mean
   co-membership with its tied articles, mean over articles; (c) person level — mean co-membership among a person's
   articles, mean over persons. Same weights in both approaches. — DONE (RL-420), content-dependence check DONE (RL-421)
2. **Representation artefact?** My statement "ideas enter through which articles people write, not through a separate
   association between people and ideas" may be an artefact of linking authors to semantics only through articles.
   Owner's counterfactual: an author×semantics relation, or an author×article×semantics tensor (MetaFac allows it).
   Give a view on the artefact explanation. — ANSWERED 2026-11-27 (view: partly a representation artefact; the
   statement is withdrawn as a claim about the world and restated for this model; a second candidate artefact is
   the granularity of child hyperedges; staged test proposed: data check at child and parent level, within-fit
   content-dependence check, then optional author×child counterfactual fits; tensor only long-term). Owner replied:
   author×semantics is a huge assumption (negotiated wording, editors/reviewers); parents almost unique; W reduces
   granularity. RL-419 data readings; counterfactual fits and parent check dropped from the proposal; remaining:
   within-fit content-dependence check (exact count, Jaccard, W-aware; λ_child off vs on). Awaiting owner.
3. **Is the inequality of mean article memberships (m_k, Σ_k m_k²) explanation theory or observation?** Has it been
   manipulated to test whether λ_child then still adds grouping the data do not support? (Answer so far: observed
   co-variation plus a counterfactual on fitted memberships, not an intervention on the fit.) — ANSWERED (RL-423:
   no seed-level co-variation; descriptive, not a mechanism; in-fit intervention offered, not recommended now).
4. **(2026-11-27, later)** Wording of "level of a person's article grouping is mostly social": owner asks for caution
   (no direct author–semantic link in the model; co-authorship entangled with shared affiliation). — ANSWERED
   with a cautious restatement; awaiting owner.
5. **Which side, social or semantic, has the stronger effect on an article's placement?** — ANSWERED: existing
   readings only partly tell (Part B overlaps confounded by profile concentration; loss-weight shares fixed by W1);
   cue-competition reading RUN (RL-422). Wording (point 4) agreed by the owner with person counts added (RL-422).
Agent incident (owner's point, 2026-11-27): a web-fetch Agent call was attempted without permission (blocked, did not
run); memory rule extended to every Agent type.
W4 DOCUMENTED 2026-11-27 (RL-424: design doc, GLOSSARY E7, M1_PROGRESS). Main W4 unit DECIDED: article level (RL-425).
Extra-seed fits NOT run (owner, RL-426); check W4 CLOSED. Stage 1 FINISHED (RL-427); D1 analysis SUBMITTED by the owner
(RL-428); the four extra D1 readings written (RL-429: idea-coherence job `fit/slurm/d1_extra_idea.sh` awaits the owner;
entity totals done; re-check and text material run after D1 / stage 2). Re-check DECIDED (RL-430): "second-best J*",
contradiction definition, J* = J1 → J2. D1 READ (parts 1–4a, RL-431–435): default J* = J2 in both approaches;
M2 shared-start correction DECIDED (RL-435); damping arm planned for study B. D1 report complete (4b, RL-436);
journal–semantic step 1 read, step 2 job `fit/slurm/d1_journal_semantic.sh` awaits the owner (RL-437). Stages 2–4
decisions RL-438 (stage 4 = final refit; 10 × 5 at K₁, K₂; re-check arms J1 + J4; 3d at J* and without journals).
Stage 2 at 10 × 5 throughout (RL-439); paired-seed rule (RL-440); D1 text check + quantitative checks done (RL-441–443);
owner proceeds with J* = binary journals (RL-444, contingency for K ≥ 20). Next: stage-2 code (open: λ_child at
non-coarse K), study B plan, reports. UPDATE 2026-11-29: λ option A decided, stage-2 jobs built and
SUBMITTED (RL-445/446); stage-2 analysis written and tested (RL-447), band reading B1 decided (RL-448); run
`PYTHONPATH=. python -m fit.stage2_analysis --journal --out fit/results/stage2/stage2_analysis.json` after m1_stage2_post. Content-dependence check run (RL-421). UPDATE 2026-11-30: stage 2 at 1,998 / 2,400 fits (K 32 running); idea coherence of the stage-1 arms READ (RL-449): binary journals neutral on the reference reading at K 5–13, lower at K 20; damping restores; 0.65 costs idea coherence, most with journals.

## State (2026-11-25, ticket 107 M1 — stage 0 closed except λ-calibration extras; designing stage 1 (D1))

Records: RUN_LOG RL-371–RL-394; design doc entries 2026-11-24/25; FINDINGS §33 (weighting trades idea for social
coherence), §34 (regulariser beats child×child relation); D1_journal_preregistration.md §8 (update 2026-11-25).
**Decided 2026-11-24/25 (owner's words in the design doc):** held-out score uses main-setting weights; coverage group
level; item (l) closed (sufficient members: tiers core ≥ 0.5 / member ≥ 0.3, child + article facets required, robust
minimum median − 2.5 × scaled MAD on log counts, zero always fails; member-mass reading reported); W1 in both approaches,
0.65 weighting arms in both approaches for stage 1 / 3; λ rule C with amendment → r* approach 1 {3: 0.3, 5: 0.3, 8: 0.45,
13: 0.3, 20: 1.0}, approach 2 {3: 0.3, 5: 0.3, 8: 0.3, 13: 1.0, 20: 1.0}; stability compared only at equal r (decision A);
regulariser kept over the child×child relation (decision rule; FINDINGS §34); stage-1 counting fraction 0.2 (stricter
fractions to discriminate ties); stage 1: both studies, B after A; 10 hold-out groups × 5 seeds; all five coarse K;
D1-M1 restated (semantic-equal existence; value reported; Δ = Jx − J1; δ = 10 % of J1's semantic gain, hold-out
half-split margin reported); D1-M2 restated (articles primary; Track A / B + co-membership agreement; permutation test of
cross- vs within-arm agreement, 999 label shuffles within groups). Banned term recorded: "neighbour" (memory).
**W4 swap DONE (RL-413): no flag in any cell (2 of 5 not testable); stage-1 λ unchanged. **Stage 1 SUBMITTED 2026-11-26 (RL-414)** → then `bash fit/slurm/d1_analysis.sh`. W4 corner levels (RL-415) reported: term adds content-independent grouping of a person's articles (not caught by flatness); 2 cells not testable; options put to the owner.** **λ text check deferred to after stage 2 (RL-407). Stage-1 jobs A built (`fit/slurm/stage1.sh`, 4,500 fits, not submitted); J4/J5 under KL DECIDED (RL-408: mass restored, J5 = 1/n_j; job list unchanged); submit after W4 is read. D1 analysis code WRITTEN + tested (RL-409, `fit/d1_analysis.py`, job `fit/slurm/d1_analysis.sh`); 4 implementation choices: (a) per comparison + (b) journal excluded DECIDED (RL-410, code changed, tests + stand-in pass); (d) Holm across the robustness pairs' M2 tests DECIDED (RL-411, coded); (c) step 3 = C4 DECIDED (RL-412, coded, 13 tests pass). D1 analysis code complete for the decided rules; still missing: idea coherence, entity-total diagnostic, stage-2 re-check, text-check material.** **Open, in order:** (1) [done: D1-M2 minimum 5 %, 10 % reported, Track A articles decides, RL-395];
(2) [done: D1-M3 restated — c_r = KL deviance explained vs degree-only, realised share = share of weighted loss
reduction, flag unchanged, RL-396; FINDINGS §35 approach-2 article×article below degree-only]; (3) D1-M4: permutation test + Holm (also D1-M2), 9,999 arm shuffles, 10 × 5 confirmed (RL-397); minimum Δ̄ ≥ 0.2 DECIDED (RL-399; K 20 noise check RL-398); (4) [done: D1 decision rule decided, RL-401/402 — journal problem at ≥ half of candidate K]; (5) [done: stage-1 point 6, robustness arms placed (study A; damping at J2; 0.65 at J1+J2; 5 K; λ as W1; stage-3 0.65 runs unless dominated / dominating, RL-403/404]; then remaining λ-calibration steps (swap with the term on; optional λ text
check), study B λ-calibration grid + run, stage-1 job build. Reports pending: member-mass reading
(sufficient_members.json "member_mass"). Housekeeping: membership-readings summaries with corrected R5 flag;
KL-NMF/PLSA reference check; later-stages summary; representation-invariance limitation.

## Older state (2026-11-24, ticket 107 M1 — stage 0 nearly closed; W1 kept; report 3 (λ calibration) next)

Records: RUN_LOG RL-348–RL-370; design doc entries 2026-11-23/24; FINDINGS §33; M1_PROGRESS.
**Decided 2026-11-23/24 (owner's words in the design doc):** item (l) option (a) (coverage only filter; membership
readings reported: per-entity agreement R1, co-membership agreement R2, placement R3, circularity check R4, flags R5 —
R5 corrected to each entity's own chance, RL-363); coverage acts at group level, per-fit reported; held-out decision
score uses the approach's main-setting weights (fallback: gain over degree-only reference); weighting: W1 kept in both
approaches (R-b's 0.65 for approach 2 not adopted after community readings, FINDINGS §33: social pull trades idea
coherence for social coherence); arm at semantic share 0.65 in both approaches for stage 1 / 3; R2 tie-break no longer
"largest r" (variant chosen with report 3: smallest r in band, or child×article-gain guard); child×child as a relation
deferred; idea- vs people-led text check deferred until after stages 1–2. Guidelines: numbered captioned tables; effect
size + yardstick for every difference (SESSION_PROTOCOL C.12).
**Key findings:** placed rule's Track A gap partly circular (a fifth to a third; child most); unstable entities ≤ 1–3 %;
more ties → more stable at equal spread; word term flattens W-tied child hyperedges (70 % of facet) and beyond moderate r
reverses held-out gains (RL-364); Track A rewards flattened memberships (open problem).
**Next:** see the reply listing open items (q / m; report 3 with R2 variant and flattening; Track A vs flatness; study B
λ grid; stage-1 design; housekeeping).

## Older state (2026-11-23, ticket 107 M1 — stage 0 done in both studies; λ calibration (A) and W3 check re-running)

Where things stand: `fullscale_pipeline/m1/M1_PROGRESS.md`; RUN_LOG RL-295–RL-347; design doc entries 2026-11-19…22.
Study A = build with genre hyperedges (`psych_trial_v3`); study B = without the 953 genre hyperedges
(`psych_trial_v3_nogenre`, stages prefixed `B_`; scripts read B with `M1_STUDY=B`).

**Decided 2026-11-19…22 (owner's words in the design doc):** C3 (each study its own K / λ, also fitted at the other's);
pass 3 grid K 3 / 5 / 8 / 13 / 20 × r 0 / 0.3 / 1; J1 (λ per K, then K); mono-domain report only in stage 0; option (b)
(existence band; value reported only; candidates chosen by inspection / text check; applies to stage 2); B2 (a K enters the
band at its best r, carried at r*); no K = 32 in stage 0 (stage 2 fits it); study-B repeats at K 13; G0 (no spread guard;
words / W neighbours are legitimate context); λ rule R2 (value reported only; tie-break by stability on facets other than
child hyperedges, > 2 paired SE, else largest r); λ calibration point 1 (all coarse K, new r 0.45 / 0.6 / 0.8 or 1.5 / 2 / 3);
W-c (swap measure first) → swap measure is the swap's reading; affiliation-closure proposals 1–3; log-damping wording
final (with the clause "relative to the same relation undamped, under whichever relation scaling the main setting uses");
W3 check approved; item (l) entity criterion = coverage rule, c = 0.5 (replaces the placed rule; placed kept as a reading);
text check (optional) permitted, runs at the chosen r.
**Stage-0 candidates:** study A approach 1 K {5, 8, 13, 20}, approach 2 {5, 8, 13}; study B {5, 8, 13, 20} in both.
**Key findings:** existence flat over K, value falls with K (option b); genre causes the K 20 T1 failure; without genre
stability lower (model-wide, RL-306) and people's grouping follows ideas more (swap measure RL-332–334, effect sizes);
author×affiliation closure > 1 from single-affiliation persons / small organisations (approach 2 smaller, RL-322/324);
W term spreads ideas towards their word neighbours (RL-325–327); **under KL with Frobenius scaling the semantic domain has
83–90 % of the data pull (not 50 %); the L2.1/L2.2 recheck pre-registered for KL was missed (RL-339) → W3 check.**
**Running (CSF3):** λ calibration A resubmitted (fits 25132000, post 25132001; 48 missing fits); W3 check resubmitted
(25132002 / 25132003; 2 missing). First check completeness (1,500 / 240), then report: W3 first (decides W1 keep vs
W2 mass weights; W2 would redo λ calibration), then λ calibration (report outline in the last reply before compaction:
completeness; r* by R2 with paired effect sizes — K 3 picks the smaller r; highest-grid-value rule not triggered
provisionally; K protocol; pass-3 readings at new r incl. a would-be V1 at approach 2 K 20 r 1.5; what follows: λ per K for
stage 1, W-a design p 0 / p 1 × 5 groups ≈ 400 fits, text check sample).
**Next, one by one (owner 2026-11-23):** (1) go-ahead to remeasure readings that used the placed rule under the coverage
rule (list RL-344 / reply: stability gate, ghost, alignment vetoes; λ-rule stability guard; Track A levels incl. start
tie-break and stability tests 1–3; placed-share flag; membership-mean view; S3 gate 1; sufficient members); (2) approve
q = 0.5, m = 1 (members among covered entities; sensitivity q 0.3 / 0.7, m 3); (3) study B's λ calibration grid (B's r*
at K 20 is 0 → steps between 0 and 0.3). Later: stage 1 design points; stage-1 counting fraction; KL-NMF/PLSA reference to
verify; later-stages summary section in the design doc (offered); representation invariance noted as a limitation.
**Standing rules added:** effect size and significance always weighed (SEs over seeds / hold-out groups are noise
yardsticks, not p-values).

## Older state (2026-11-13, ticket 107 M1 — held-out criterion and fractions decided; wiring next)

**Decided 2026-11-11 to 11-13** (end of `plans/ticket107-m1-chunk12v3-design.md`; RUN_LOG RL-214–RL-218):
- float32 default; hybrid start (NNDSVD on a seed-specific 80 % of visible anchor ties), share stays 0.8.
- Held-out criterion two-part (option D): existence = AP within tie-count classes (row band × column band of visible
  ties, bands 1, 2–3, 4–7, …; empty cells × s; classes averaged by hidden ties); value = partial Spearman among hidden
  ties controlling for the two tie counts and their product, child×article and child×parent only (0.5/0.5); existence
  weights 0.375/0.375/0.25 (affiliation matrix of the approach). Reported: uncorrected AP, AUC (overall, by band),
  degree-only rule (row ties × column ties), plain Spearman. Combining rule b: K band by existence, value only removes
  K values; S3 and C1 equal guards (each fails at a loss > 1 SE). Across approaches semantic-only score stays primary.
- Training unchanged (no two-part model). Step-size fraction 0.03 for both losses (option b: rule from the smallest fraction converging at every K; 0.01 does not converge at K = 20) (`fit/plan.py` FRACTION; stage 0
  pass 1 now float32).
- Findings: fits barely beat the degree-only rule on uncorrected existence; hidden-tie values fall with tie counts
  while predictions rise (plain Spearman −0.55 to −0.79) — revisit at λ_child calibration.

**2026-11-13 later:** two-part criterion wired (RL-219); fraction 0.03 both losses (0.01 does not converge at K = 20);
S0-M2 = two-part (option B); stage-0 comparison code `fit/stage0_compare.py` (RL-220; margins RMS of the two losses' half-split
margins; candidate K = union of both losses' bands; placed-share flag with Cohen's h ≥ 0.2); item (l) forms decided (placed
rule is the criterion; exclusions only for equal-vote membership measures). Open: l4 sizing primary; stage 0 needs permission.

**Next (older):** wire the two-part criterion into `run_fit.py` measures and `aggregate.py` (K band, S3, C1 currently read
`heldout_combined` error scores); then stage-specific comparison modules, item (l), timing test with terms on,
stage-0 pass 1 (needs owner's permission). Push via port 443 (memory reference-github-push-port443).

## Earlier state (2026-11-06, ticket 107 M1 — D1 and stage 0 pre-registered; §8.2 begins)

**Done 2026-11-03 to 11-06** (design doc addenda from 2026-11-03 (2) on; `plans/ticket107_layer2/`):
- L2.6 complete: held-out captured share; per-fold recomputation; scoring weights; band = one-SE rule on the mean over
  hold-out groups of seed means; K = 32 unconditional, coarse-to-fine inside wide intervals, extension beyond 50 by ×1.25.
- D1 (journal weighting) pre-registered: `D1_journal_preregistration.md` (measures, rule, Dunnett with own error,
  999 shuffles, K reading rule, one J* per approach with cross-fits). δ from seed halves ÷ √2 everywhere.
- Hold-out: 10 groups drawn, stage 1 uses all 10, stage 2 groups 1–5; documentation clarified (10% of eligible ties).
- Stage 0 (loss: squared error vs KL) decided and pre-registered: before λ calibration and stage 1; J2, A0, terms off,
  coarse K, groups 1–5, conditional K = 32, re-check at final K; no planted worlds; measures membership agreement,
  held-out ranking (AUC 3+ band; owner's periphery hypothesis), cross-scoring, seed stability, per-entity AUC; text
  check optional; decision rule with squared error as default.
- Reference check of all citations (addendum 2026-11-05 (3)); plan totals 8,000 fits at S = 10.

**Next:** §8.2 in the agreed order — step 1a (principles I: role of each layer under the new selection; when an outer
penalty gets an in-loop counterpart), 1b, then in-loop mechanisms 2–6, placement map and Optuna (7); outer loop 8–12
can follow while stage 1 runs (conditions in addendum 2026-11-05 (2)). Then the M1 fit code (both losses), time one
fit, set S. Open: RDS quota for archiving U/Z (≈ 50–70 GB); delete `psych_trial_v1`? (ask).

## Earlier state (2026-11-01, ticket 107 M1 builder)

**Current work:** chunk12v3 builder for the Psychology trial (**2,136 articles** after RL-204/205) — written, checked,
committed (b590d57); **full build not yet run: waiting for the owner's go** (estimate 5–10 min, < 3 GB; output to a new
directory on RDS). Record: `plans/ticket107-m1-chunk12v3-design.md` addenda 2026-11-01 (1)–(5); RUN_LOG RL-204, RL-205.
- Layer 1 all decided: article×article option (c); partial row normalisation of article and parent rows; two idf
  (`idf_article`, `idf_parent`); child×parent n = nested + 0.6325·cousin; soft model-name ladder in W incl. lineage
  tiers (weights 0.5, same design from scratch 0.25, unchecked 0.25); Grover false positives removed per article
  (`corpus_statistics/focal_false_positive_units.csv`); pegboard "GPT" articles dropped.
- Code: `fullscale_pipeline/m1/` — `chunk12v3.py`, `model_name_map.py`, `test_chunk12v3.py` (41 checks),
  `trace_chunk12v3.py` (real records; brute force = prefix filter for W).
- After the build (permission asked): measurements agreed earlier (cost of hidden empty cells; eligible hyperedges;
  column normalisation for hyperedges with no tie in W); report new numbers next to the old (trial lost 3 articles and
  15 Grover units). Then layer 2, §8.2 mechanisms, KL version of M1, full-corpus "GPT" homonym screen.

## Earlier state (2026-10-21, after RL-169; history)

**Current work:** ticket 107 P1 (data quality) — corpus extension and incremental pipeline **done**; next is the G3
production rerun. Records: RUN_LOG RL-155 to RL-169; method `fullscale_pipeline/retrieval/STAGE_AB_METHOD.md`
(Stage A/B rules, F2 and statement manual checks with the exact reader prompts); run plan and results
`fullscale_pipeline/INCREMENTAL_RUN.md`; lists `fullscale_pipeline/retrieval/stage_b_lists/`.

**Done (2026-10-19 to 10-21):**
- Full-text candidate search → downloaded corpus `LCS/pure_text_corpus_gap/` (118,590 files).
- Stage A (original preprocessing on the new files, P0–P2 with the new matcher `focal_terms_v3.py`, two matcher bugs
  found and fixed) and Stage B (release-date and homonym hit rules; F0 all hits rejected, F1 AI-use statement only, F2
  ambiguous only). F2 manual check: 12 Haiku batches + assistant (neural-LM rule: only *neural* language models are
  focal). **New articles kept: 15,563** (`gap_stage/gap_article_list_after_ab.txt`; 5,821 from 2026, kept for now by
  owner decision).
- Current corpus cleaned by the same rules: 980 articles excluded (`LCS/article_exclusions_stage_b.csv`: 789 statement
  only, 104 all hits rejected, 87 F2 other sense) and false hits inside kept articles removed.
- Incremental pipeline (P2 v3 on the current corpus → P6 on CSF → P7 with frozen REF ids → G2 on CSF + local → merge):
  **`PG/g2_v3_1/` — 49,346 articles (33,783 current, 15,563 new), 816,678 sentences, 825,693 units, 12,690 citation
  works; all traceability checks passed** (`check_report.json`).
- Error found and corrected (RL-169): the broad statement rule had removed ~6,200 research sentences inside kept
  articles; all 6,205 checked by Haiku readers + assistant: 1,222 statements removed, 4,983 restored.
- Design decisions recorded: G3 item 11 (sentence-scoped cousins; typed links contains / co-occurs / embedded; no
  parent–parent links) and the ticket-107 addendum (separate nested vs co-occurring relations; frequency-based
  down-weighting of generic material, to be tested).

**Remaining, in order:**
1. **G3 production rerun — DONE (RL-175, 2026-10-22).** CSF check 23664260 passed; array 23664753, 50/50 tasks exit 0,
   0 problems; merged to `PG/g3_v2/`: 41,778 valid articles, 6,953 excluded, 615 without a parent; 804,702 units,
   905,585 parents, 2,082,569 cousins. Inputs: RL-171–RL-174 (lists for the merged corpus, v3 matcher, checkpoint fold,
   group-4 decisions incl. Haiku review and the model/method line, homonyms, statement check).
1b. **G3 final rerun — DONE (RL-176 to RL-182, 2026-10-23).** Model names one atom per model at tier level (vendor names to
   the family), word clean-up, notation units removed; second reading by Sonnet (κ 0.96–0.98, STAGE_AB_METHOD.md §8);
   incline run: `PG/g3_v2/` 41,752 valid, 641 invalid, 6,953 excluded; audit 0 problems. Kept: `PG/g3_v2_rl175/`, `_rl178/`.
   Open, small: ~60 checkpoint settings in reversed or glued forms (base-BERT, Mistral7B); formula fragments with Latin
   variables inside prose (salign, cctx) not measured; lower-case hub spellings (xlm-roberta-base) not matched by the v3
   matcher (upstream). **Next: M1 merge discussion (ticket 107)**; to do there: count semantic sparsity under different
   model-merging levels (design doc addendum 2026-10-22).
   RL-183 (D5 read, open points measured): asides misattach a focal term in about 8–12% of 2,832 aside units; words glued
   across an em dash become junk atoms (ai_the, sam_is …; 1,129 occurrences incl. legitimate en-dash compounds and ranges);
   numbers to be left out of the modelling in M1 (owner).
1c. **G3 RL-185 rerun — DONE (2026-10-23).** G2 dash re-parse (13,050 sentences) merged to `PG/g2_v3_2/` (G3's input
   now); A1 name rules, formula-token rule, lower-case hub spellings (730 mentions), GPT-OSS/J/Neo joined (917). Incline run:
   `PG/g3_v2/` 41,754 valid, 639 invalid, 6,953 excluded; audit 0 problems; kept `PG/g3_v2_rl182/`, `_rl185_try/`.
   CSF check renewed, not yet run on CSF (optional: `sbatch PG/scripts/g3_v2/check_csf_g3_v2.sh`).
   **Open, waiting for the owner:** A3 part 2 — 688 distinct sentences (833 spellings) in 307 valid articles lost upstream
   because the v3 matcher missed lower-case spellings; needs P2 with the extended matcher -> P6 -> P7 (frozen REF ids) ->
   G2 -> merge `g2_v3_3` -> G3. Then B3 (author dedup stats, 2026 decision), B5 housekeeping, M1 discussion.
1e. **Metadata and author identity — DONE up to the subset choice (RL-187 to RL-192, 2026-10-24/26).** Working corpus v2
   = RL-186 valid minus 113 retracted = 41,640 (`corpus_statistics/working_corpus_v2_pmcids.txt`); PubMed and OpenAlex
   metadata for all (bylines, affiliations, NLM journals, OpenAlex works, institutions, topics); B5 housekeeping
   (RL-155b; `LCS/article_whitelist_v3_1.txt`). Author rules decided (owner), methods in
   `fullscale_pipeline/AUTHOR_IDENTITY.md`: 1d PubMed ORCID preferred; R3 faulty ORCID labels removed; R2 and R6 delete
   bylines under OpenAlex IDs that cannot be deduplicated with certainty (306 + 844 bylines, 7 articles leave); R1 merge
   through shared ORCIDs; R4 strict linking of the 12,150 unidentified bylines; R5 institutions to the nearest
   university parent. Simulated, not yet applied: the author table is built after the subset choice. The OpenAlex key is
   given by the owner in the dialog when needed, never stored.
   **Trial subset (RL-193, 2026-10-26):** owner chose a discipline-based subset; candidate table built
   (`corpus_statistics/subset_candidates.py`, `subset_candidates.json`, per-article CSV; NLM Catalog cache). NLM Broad
   Subject Terms unusable as the source (54% coverage, megajournal "Science"); OpenAlex primary-topic field used. Coverage
   flat across fields; model diversity vs subfield structure trade off. **Chosen: Psychology (primary topic).** Non-LLM "language model" mentions demoted (RL-196, targeted G3 rerun into
   `PG/g3_v2_lm_demotion/demoted/`, 93 articles out); field review (RL-197/198, owner dropped 20, 2 pending):
   **trial list `corpus_statistics/psychology_trial_pmcids.txt`, 2,139 articles** (RL-199/200).
   **Data preparation (RL-200):** institutions → organisations (`institution_organisations.py`, 2,716 → 2,570); author
   table (`author_linking_v2/author_table.py`, reproduces the simulation; Psychology 10,051 persons). Open for the owner:
   research organisations, health systems, French experimental universities, no-ID bylines, 4 no-PMID articles; A3 part 2
   proposed deferred (14 Psychology articles). Next: weighting inside each matrix, then the chunk12v3 builder.
   **Next:** then A3 part 2 (lost sentences), then the M1 author table and matrices.
   **2026-10-26/27 (RL-201 to RL-203):** owner decisions on organisations (research organisations not merged; health
   systems merged with safeguards; French experimental universities stay groupings) → 2,716 → 2,519 (+PMC header: 2,520);
   4 no-PMID articles' bylines from the PMC header aligned to OpenAlex (21/21, `pmc_header_bylines.py`); trial list
   2,139, nothing pending. **A3 part 2 DONE (RL-203, 2026-10-27):** 379 recovered sentences in 180 articles
   (`PG/g2_v3_3/`, G3 rerun: audit 0, no status change; RL-186 output kept as `PG/g3_v2_rl186/`, old demotion run as
   `g3_v2_lm_demotion_rl196/`); trial +33 sentences in 11 articles, trial list and LM demotion unchanged. Error found and
   fixed during the run (9 cleaned sentences re-added by P6; G2 joined 7 hub spellings). **Next:** weighting inside each
   matrix (design doc §5 item 3), then the chunk12v3 builder.
   **2026-10-27 relations and regularisers (design doc addenda 2026-10-27):** matrices child×parent, child×article,
   article×journal (+ author×article, author×affiliation in approach 1; article×affiliation in approach 2);
   child×child = regulariser (idf-weighted Jaccard, τ 0.4, ≥5 ties); article×article = relation matrix in approach 2, regulariser as
   fallback (CORRECTED 2026-10-29: the assistant had wrongly recorded the regulariser as the owner's choice; damped Jaccard weight); no affiliation×affiliation. Penalty (λ/N)ΣΣ(W_ij/d_i)‖p_i−p_j‖², λ outside
   Optuna, calibrated on held-out ties at every K (one λ if the optima agree, else nested hold-outs). Since decided (2026-10-27/29): squared
   Euclidean, divide by N, τ 0.5 arm, warm-up 300, citation/URL tokens masked, full gradient (stop-gradient withdrawn),
   GLOSSARY.md, W by brute force with prefix filtering alongside. Decided 2026-10-29: λ per K (paired ~2 SE test, else
   nested hold-outs); fallback article×article regulariser same form, order floor → λ_child → λ_article; idf over the trial
   subcorpus; k≈11 only as an arm if λ_child gives no gain. Hold-out decided 2026-10-29 (design doc addendum 2026-10-29: 10%, stratified, 10 groups/5 used, eligible from 2 ties, article×journal excluded, held-out score = main λ criterion). Layer 1 decided 2026-10-30 (addendum 2026-10-30): child×article log(1+tf)·idf with row ← row/‖row‖^½; one child×parent matrix, cousin tie = half a nested tie's influence (1/√2 under squared error); order layer 1 → loss (squared error vs KL) → layer 2. Layer 1 completed 2026-10-30/31 (design doc addenda 2026-10-30 (2), 2026-10-31, 2026-10-31 (2)): author×article 1/√n; author×affiliation and article×affiliation split bylines 1/k, rows scaled to squares summing to 1; journals binary, no idf; article×article diagonal masked; child×parent n = nested + 0.633·cousin occurrences, value idf·log(1+n), idf over parents; model names kept at tier level with soft similarity in W (0.95/0.8/0.66/chatgpt 0.5/domain-adapted 0.5); unknown affiliations missing cells; M1 built for squared error first (KL version later for the β comparison); per-entity fit and coverage reporting planned; background component deferred. Next: builder chunk12v3 (needs owner permission to run), then layer 2 and the §8.2 mechanisms agenda. Pending owner: missingness technique (missing cells vs
   placeholders), later.
1d. **G3 RL-186 rerun — DONE (2026-10-24).** G2 positions pass (`PG/g2_v3_2_pos/`, 825,554 of 825,698 units exact):
   provenance per hyperedge; focal names replaced and placed by their own positions (two pre-existing errors fixed);
   contrast words kept (without, versus, than, unlike, in_contrast). `PG/g3_v2/` 41,753 valid, 640 invalid, 6,953
   excluded; audit 0 problems; CSF check renewed and passed on incline. Kept: `PG/g3_v2_rl185/`, `_rl186_first/`,
   `g3_v2_rl186_trial2/` (owner may delete the last two).
   **Next, owner decisions 2026-10-24:** first M1 trial without the temporal extension, on a subset (one discipline or
   one model family, cleaner data). Data look and proposal: design doc addendum 2026-10-24; waiting for the owner on
   field vs family, discipline source, OpenAlex/NLM fetch, size. A3 part 2 (lost sentences) still to do, after the
   whitelist cleanup (B5).
2. Small known item: the open RL-118 leak (citation numbers left as words). ("BERTH" checked in RL-172: a genuine
   model, BERT for hydrology; no exclusion.)
3. D5 count of dash-enclosed asides (approved), on the G3 output.
4. Author-deduplication statistics by year for the new articles (OpenAlex/PubMed author fetch; OpenAlex key from the
   environment only), then the owner's decision on 2026 articles.
5. Re-verify the P1 trial checks; P2 weighting; the chunk12v3 trial matrices (slices 2020/2021).
6. Housekeeping: RUN_LOG has two entries numbered RL-155 (owner to say how to merge); `LCS/article_whitelist.txt` still
   lists the 980 excluded current articles (only P0–P2 read it; the exclusions are applied in `g2_v3_1`).

## Owner decisions (2026-10-20/21, summary; details in RUN_LOG)

- Keep the overnight high-recall candidate list; clean it rather than hunt more 2026 articles; ignore the 591
  morning-only and 161 unfetchable candidates.
- Drop articles with no focal sentence; drop articles whose only focal sentences are AI-use statements (statements are
  not analysed); drop obvious false positives (release date, homonyms, repository venues).
- F2: manual check with Haiku readers for clear cases, the assistant for hard ones; only *neural* language models
  count as focal.
- Keep 2026 articles for now; decide after the author-deduplication statistics.
- Apostrophe re-parse rule applied to new sentences as well as the 876 old ones.
- Traceability: one record per article, no reused ids, hashes recomputed, check report before G3.
- Cousins scoped by sentence; nested and co-occurring ties are different relations; generic material to be
  down-weighted by a tested frequency rule; parent–parent links not needed (traced via sentence and article).
- Sentence-level statements inside kept articles: every candidate checked (Haiku + assistant), not removed by rule.

## Owner input (2026-10-19, verbatim decisions, recorded on request)

- **D4.1:** approved; implement (done in the test script; production run in step 5). Citations with apostrophes:
  checked, names and REF ids kept (RL-150).
- **Failed hard cases:** B06 "Not only did GPT-4 pass the exam, but it also outperformed the residents" — the verb "did"
  is visible and special not-only/but-also rules exist, so the failure is surprising; A12 "GPT-4 as well as BERT was
  evaluated on the exam" — "was evaluated" is a compound predicate. Investigate whether the right post-processing code
  was applied and at which stage the error occurs; fix it if feasible; if not feasible or a trade-off, estimate how
  frequent the error is and report.
- **D2 groups 1–3:** approved ("more elegant to add these model aliases into the list"); CT-BERT → `ct_bert` approved.
- **D2 group 4:** approved with one addition: consider only articles, historical articles and all types of reviews;
  other types are disregarded. Start with it; while it runs, do work that does not depend on it (e.g. the failed hard
  cases; except for the D5 incidence count, new sentences are not needed for that).
- **New papers:** check whether new papers should be added — only those with missed models, not instruments.
- **Incremental run:** a good idea; approved in general, but be systematic: first agree on the other things, then launch.
- **D6:** sentence-centric approach agreed — one parent per clause holding a focal term; each argument holding a focal
  word is a focal hyperedge (several allowed); a focal hyperedge may hold several focal words; a clause with a focal term
  is never a cousin; the rule changes types and removes no words or hyperedges. Document it.
- **D5:** count of dash-enclosed asides approved; the corpus to count on is defined after the hyphenated model names
  are solved.
- **Clitic main verbs** → be/have/will/would: approved ("a great point").
- **Second round (2026-10-19):** G2 apostrophe fix — test on real and hard cases before any re-parse; O08 ("not only
  matched but exceeded human scores") — output acceptable: "exceeded human scores" is a legitimate clause related to the
  parent but not part of it; clinical trials / protocols excluded (a separate genre, rarely included in such corpora), so
  the allowed types are research articles, historical articles and reviews.
- **Third round (2026-10-19):** re-parse of the 876 sentences with an apostrophe parsed as a verb approved for the to-do
  list; the sequence approved in general; new papers: retrieve the ids and the papers following the group-4 proposal,
  check whether they are already in the list, run the preprocessing on them (P0 regions, ..., blocks); existing
  articles also need their block extraction updated where they contain the missed aliases. **Keep rule for new papers
  (owner):** the same rule as originally — an article is kept if at least one focal term (new matcher) is found in its
  plain text (P2: a focal sentence), not only in title/abstract. Also: say where CSF or external APIs are needed.
