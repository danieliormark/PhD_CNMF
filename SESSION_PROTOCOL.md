# SESSION_PROTOCOL.md — Standing conditions for chunk13v9 work

> Referenced by prompts as "standard diagnostic conditions" or "standard patch
> conditions". Read once per session; do not re-state these in each prompt.
>
> Companion to CLAUDE.md (architecture, contracts, defect register) and
> FINDINGS.md (analytical results, refuted hypotheses, open questions).

---

## A. Session types

Every prompt declares one:

- **DIAGNOSTIC** — measure only. `chunk13v9.py` is not modified. Scratch scripts
  only. Findings inform a decision the user has not yet made.
- **PATCH** — `chunk13v9.py` may be modified, but only as specified. Nothing
  outside the stated scope.
- **PATCH + VERIFY** — patch, then measure the effect of the patch.

If a prompt does not declare a type, ask before starting.

---

## B. Standard run settings

Unless a prompt overrides them:

```
config           C6 (maximal topology, exercises the most relations)
K                4
slice            T1 (Star_extended_matrices_t1.pkl)
lr               0.01
positivity       clamping (NOT softplus — see FINDINGS §6 / CLAUDE §4.8)
epoch ceiling    2000, with the existing relative early stop
seed             MASTER_SEED
threading        torch.set_num_threads(1)
```

**`lambda_l1` and `lambda_z_offdiag` have no default.** Both are under active
research (§G) — a documented default would quietly become the de facto setting
for decisions nobody made deliberately, which is how `lambda_l1 = 0.01` ended
up unremarked in the gauge-invariance runs. **If a prompt calls for a fit and
does not state both lambdas, stop and ask rather than assume.**

Data paths:
```
T1  /mnt/hum01-home01/p91688di/tensor_data_staging/toy_large/outputs/Star_extended_matrices_t1.pkl
T2  /mnt/hum01-home01/p91688di/tensor_data_staging/toy_large/outputs/Star_extended_matrices_t2.pkl
decoders  .../Star_epistemic_decoders_global.pkl   (contains idf_global; nothing in 13v9 loads it)
```

---

## C. Reporting rules

1. **Per facet and per relation. Never aggregate across them.** Aggregation has
   twice hidden the finding — the `journ` collinearity was obscured by a mean,
   and per-relation permutation structure was invisible in per-run summaries.

2. **Distributions, not point estimates**, wherever a distribution is
   meaningful: min / p10 / p25 / p50 / p75 / p90 / max / mean.

3. **Full matrices when a matrix is the object of study.** Print the K×K, don't
   summarise it.

4. **Flag any run that hits the epoch ceiling.** Do not report its numbers as
   converged. State its `math_loss` so comparability can be judged.

5. **Live vs all entities.** Any statistic derived from `U_prob` or `U_norm`
   rows must be reported over live entities (via `build_presence_masks()`),
   and separately over all entities where the comparison is informative.
   ~40–60% of entities per facet are structurally dead — see FINDINGS §5.

6. **State assumptions explicitly before building on them.** If a prompt asserts
   that two runs are comparable, or that a quantity is invariant, verify it and
   say so. A mis-stated premise has cost a full test cycle at least once
   (FINDINGS §8).

7. **Do not resolve ambiguity by adding runs.** Report what was measured and let
   the user decide.

8. **If K and configuration disagree on a conclusion, that is the finding.**
   Report both rather than reconciling.

9. **Scope-adjacent discoveries: report, don't chase.** A session diagnosing one
   question sometimes surfaces something in scope-adjacent territory it wasn't
   looking for — the permutation finding emerged this way, from an audit aimed
   at something else. When that happens: report it clearly, do not act on it,
   and do not expand the session's scope to pursue it further. This is implied
   by rule 7 for the specific case of ambiguity, but applies more generally —
   an unplanned finding is not licence to start a new investigation inside the
   current one. Surface it, let the user decide whether it becomes the next
   session's subject.

10. **Define new terms/entities at first use; mind Occam's razor.** Any process
    noun introduced into a plan or explanation that isn't already standard in
    this codebase or the literature (e.g. "gate", "damping" as informal slang,
    a named phase or stage) must be defined in one plain sentence the first
    time it's used — not left for the reader to infer from context. Before
    proposing a new mechanism, parameter, or pipeline stage, check whether an
    existing one already does the job (ticket 84's design pass found this
    twice: the §9 justification and the `S_Art_Journ` "low risk" claim both
    turned out to name work an existing mechanism already did, or didn't do,
    contrary to the initial framing). Prefer the smaller addition — reusing an
    existing formula/function over inventing a new one, a config flag over a
    new file, no new tunable over a tuned one — unless the simpler option is
    checked and found genuinely insufficient, not just assumed to be.

11. **Plain, precise language over metaphor or slang — extends rule 10 from
    naming to prose generally.** Explain a mechanism by saying exactly what it
    does, with the actual numbers, rather than reaching for a figurative label.
    Concrete precedent: "resolving-power ceiling" was used to describe why
    `S_Art_Auth`'s diagonal concentrates on few communities, flagged as
    obscure, and corrected to a literal description — what the diagonal
    values mean, what "resolving" a community concretely means, tied to the
    actual tie counts (218–258) driving it. When a plain-language explanation
    and a named-concept explanation would convey the same thing, use the
    plain one; do not introduce a new label for something a sentence can
    already say directly.

12. **Effect size and noise yardstick for every reported difference; numbered,
    captioned tables (owner, 2026-11-24).** Every difference shown to the owner
    carries its effect size (absolute, and relative or in seed SDs) and a noise
    yardstick (n × SE, naming which noise — hold-out draws, seeds), or states
    explicitly "not applicable, because …". SEs over seeds or hold-out groups are
    signal-to-noise yardsticks, not p-values. They are built into the reported
    numbers and their interpretation, not set out in a separate section on whether they
    change the conclusions (owner refinement, same day). Tables are
    numbered (Table 1, 2, … across the report) and captioned: what a row is and
    what every column reports (quantity, unit, whose share of which total, how
    summarised), so that short column names are never left to inference.

---

## D. Persistence

- Numeric results go to `diagnostic_results/` under `chunk13_execution` — **not**
  the scratchpad. The scratchpad has reset mid-session more than once, losing
  scripts and results.
- **Save `U_final`, `Z_final`, `U_scales`, and `diagnostics` for every run,
  unconditionally** — not just runs judged "likely to be re-examined." That
  judgement isn't reliably knowable in advance: Run 3 and Run 11 were discarded
  as unlikely to matter and became necessary two prompts later. A few MB
  against a full re-fit is not a close trade.
- **Every results file carries its own full run configuration.** Alongside
  whatever the file's specific numbers are, record: config, K, slice, lr,
  `lambda_l1`, `lambda_z_offdiag`, seed, epochs run, and the `converged` flag.
  This applies retrospectively as a going-forward practice, not just to new
  finding types — a results file re-read months later must be self-describing;
  it should never depend on the prompt history to know what it was measuring.
- Name files after the test, e.g. `permutation_test.json`.
- **Scripts persist alongside their results, in `chunk13_execution/diagnostic_scripts/`**,
  name-matched to their output (`partB_term_variance.py` ↔ `partB_term_variance.json`).
  Rule of thumb: **if a script writes to `diagnostic_results/`, the script is
  itself a result.** A results file records *what* was measured (its
  `_run_config` block); only the script records *how* — which normalisation,
  which masking, which of several defensible measures. Lose the script and the
  JSON's numbers stop being interpretable. The scratchpad is for genuinely
  throwaway probes only: it reset again on 2026-08-15 and took
  `threeway_mass_check.py`, `step1_domain_balance.py`, and
  `uscales_normalization_check.py` with it, while their result files survived.
  Rewriting a lost script is not merely expensive — a reconstruction that
  differs subtly produces numbers that silently aren't comparable to the old
  ones.
- **Every `.py` file carries a 2–3 line header annotation**: `# WHAT:` (one
  sentence on the question it answers) and `# OUT:` (the results file it writes,
  plus any setting that dates it — e.g. `permutation_test.py` ran at
  `lambda_l1=0.01`, before ticket 78 fixed it at 0.0). This is what lets a later
  session — or a fresh chat with no context — tell at a glance which file it
  needs, without opening and reading each one.
- **Fits are cached.** `diagnostic_blocks.fit_or_load()` writes every fit to
  `diagnostic_results/tensors/`, keyed on a hash of everything that can change
  the numbers — config, K, slice, both lambdas, seed, init mode, epoch ceiling,
  lr, `BLOCKS_VERSION`, and a content hash of `chunk13v9.py` itself. Editing the
  solver therefore invalidates every cached fit automatically; a stale fit can
  never be silently returned against changed code. Prefer `fit_or_load()` to
  re-fitting: it makes re-analysing the *same* fits under a different measure
  cheap, which is what keeps competing measures comparable to each other.
- **`chunk13v9.py` and `diagnostic_blocks.py` are mirrored into the `PhD_CNMF`
  GitHub repo**, at `chunk13_execution/chunk13v9.py` and
  `chunk13_execution/diagnostic_blocks.py` (added 2026-09-22, so a session
  without the `tensor_data_staging` mount — or a remote/cloud agent — can still
  read current production code without VS Code access). **The mount at
  `tensor_data_staging/toy_large/chunk13_execution/` remains the one working
  copy; the GitHub copy is a mirror, not a second source of truth.** Whenever
  either file changes on the mount, re-copy both into `PhD_CNMF/chunk13_execution/`
  and commit in the same session that made the change — don't let the mirror
  silently drift. Before trusting the GitHub copy for anything (reading it from
  a session with no mount access), diff its content hash against the working
  copy if both are reachable; if only the mirror is reachable, say plainly that
  its currency as of the mount's last edit can't be verified from that session,
  rather than presenting it as guaranteed-current.
  Since 2026-09-30 the mirror also holds `submit_chunk13v9.sh` and
  `merge_chunk13_reports.py` (the production launcher and report merge); the
  same rule applies to them.
  Since 2026-10-01 also `select_models.py`, `cross_machine_fit.py`,
  `check_cross_machine.sh` and `chunk14_star_profiler.py`.
  Since 2026-10-02 also `ticket102_calibration/` (the concentration-term
  calibration and text-check scripts, FINDINGS §31; record only, not run by the pipeline).
  Since 2026-10-03 also `stability_calibration/` (`facet_stability.py` and its outputs for the
  C2 and C6 K=4 knee models, FINDINGS §32; diagnostic, not run by the pipeline).
  Since 2026-10-07 also `chunk13v10.py`, `submit_chunk13v10.sh` (ticket 105, the temporal prior) and
  `temporal_calibration/` (its tests T0-T3 and the T5 harness, CLAUDE.md §4.25; diagnostic, not run by the pipeline).

---

## E. Verification expectations

- `py_compile` after every edit in a PATCH session.
- Any reimplementation of the training loop in a scratch script must be checked
  against real `run_inner_solver` on an identical config — report the agreement
  in epochs and `math_loss`. **`diagnostic_blocks.fit_instrumented()` discharges
  this once for all scripts that import it** (`python diagnostic_blocks.py
  --verify`, recorded in `diagnostic_results/blocks_agreement_check.json`; last
  run bit-identical on C6/K=4). Re-run it after any edit to that function or to
  `run_inner_solver`. A script that hand-rolls its own loop instead still owes
  the check itself.
- Any fast path (trace identities, masked computations) must be checked against
  a dense or hand-computed equivalent on at least one case — report the
  agreement.
- **Read a script's entire file for side effects before executing any part of
  it — not just the section intended to use.** A module-level operation can
  run before, or independent of, a `# EXECUTION`-style marker or an
  `if __name__ == "__main__":` guard; slicing a file at a comment boundary and
  assuming everything above it is side-effect-free is not verification.
  Concrete precedent: `toy_large/postprocessing_4h.py` and
  `toy_large/7.5postprocessing_4hbased_correct.py` (upstream of `chunk12.py`)
  both purge `corpus_curated.sqlite` as a module-level side effect, before
  their own `# EXECUTION` marker — executing only the portion believed to be
  "just function definitions" destroyed the curated database (2026-09-01,
  recovered from a NAS snapshot, no data lost). Do not execute any part of
  either file again without first reading it in full; the same caution
  applies to any script not already known to be side-effect-free.

---

## F. Determinism

- `torch.set_num_threads(1)` makes **same-process** repeats bit-identical.
- **Cross-process** reproducibility is approximate: same seed, separate
  interpreter launches have given 925 vs 976 epochs with `recon_loss` differing
  by ~3e-4. Trajectories are not diverging — the early-stopping trigger fires at
  slightly different points. Report such differences; do not treat them as
  failures.

---

## G. Out of scope unless a prompt explicitly opens them

Do not modify, and do not "helpfully" adjust:

- `lambda_z_offdiag`, its range, or the Z off-diagonal penalty
- `lambda_l1`, its range, or the sparsity term
- Z structure (diagonal constraint, initialisation)
- Module 3 §3's coherence check
- Trial counts (`SCOUT_TRIALS`, `DEEP_DIVE_TRIALS`, `K_LIST`, `CONFIG_IDS`)
- The 50/50 domain alpha weighting
- Anything in CLAUDE.md §4 (locked design decisions)

Each of these is under active discussion. Changing one silently invalidates
measurements taken against it. See C.9 for what to do when a session surfaces
something in this territory without being asked to.

---

## H. Documentation

- **FINDINGS.md and CLAUDE.md are written to only on an explicit, separate
  instruction** — never implied by a request for a report, an audit, a summary,
  or by having produced a finding worth recording. A report is chat output by
  default, full stop. When writing to either file *is* requested, the specific
  section(s) to write should be named. These two files are the source of truth
  for future sessions and for a fresh chat with no other context; anything
  drifting into them unreviewed propagates silently from then on.
- When writing is requested: close or update tickets in CLAUDE.md's register
  for anything fixed; add analytical findings to FINDINGS.md, including
  **refuted** hypotheses — §11 exists so that failed ideas are not retried.
- If a finding contradicts something already recorded, say so explicitly rather
  than adding a second, conflicting entry.

---

## I. External API / bulk data-fetching scripts (PMC/Entrez, S3, etc.)

- **Before running or modifying a script that queries an external API in bulk**, check
  whether an API key or registered-identity path exists and would materially change
  feasibility or runtime — request/register one if the unauthenticated rate limit would make
  the run slow or risk throttling. Concrete precedent (2026-09-23): `query_pmc_entrez.py`
  (`/mnt/hum01-rds/Basov/p91688di/`) self-throttles to ~2.86 req/s to stay under NCBI
  Entrez's anonymous 3 req/s cap; a registered NCBI API key raises that to 10 req/s, cutting
  runtime roughly 3x. Not needed for a single one-off run at that script's query breadth, but
  worth having before repeated or much larger runs (e.g. later `efetch`/`esummary` calls at
  full 22k-corpus scale).
- **Also check that identifying fields actually contain real values, not template
  placeholders** — an `email`/`tool` parameter (or equivalent) left as a literal placeholder
  defeats the purpose (it's how the API provider reaches you before blocking, not after).
  Found still unset in `query_pmc_entrez.py`'s `EMAIL` constant (`"your.email@manchester.ac.uk"`,
  literally the placeholder) as of 2026-09-23 — flag this kind of thing rather than running
  past it silently.

---

## J. Full-scale pipeline: keep a reproducible record (standing rule, added 2026-09-24)

The full-scale corpus is documented for reviewers in `fullscale_pipeline/PIPELINE.md` (stages,
scripts, inputs and outputs, order) and `fullscale_pipeline/RUN_LOG.md` (append-only). It covers
the full-scale pipeline only. The pipeline is expected to change, so the record must change with it.

- **Every action that touches full-scale data or code** — a query, download, preprocessing step,
  graphbrain run, matrix build, solver run, or an edit to any script or word list under
  `/mnt/hum01-rds/Basov/p91688di/` — **names its stage ID** (R1, P1, G2, …) and gets a
  `RUN_LOG.md` entry: date and time, exact command, host (`incline` or CSF3), SLURM job ID,
  sha256 of each script used, inputs and outputs with counts, outcome. Write it when the action
  happens, not afterwards from memory.
- **Editing or replacing a script is a deviation.** Add a row to PIPELINE.md §5 (what, why, date,
  affected stages), update the stage row in §1, and mark every downstream stage `DONE-stale` until
  it is re-run. Stage IDs do not change when a script is replaced; the script column does.
- **Mark the provenance of every fact**: `[LOG]`, `[CODE]`, `[MTIME]`, `[DERIVED]` or
  `[INFERENCE]`. Never present an inference as log evidence.
- **Before re-running a stage, back up or rename its outputs.** Most stages delete and rewrite
  fixed file names (PIPELINE.md §6, item 4).
- **Keep the main record pure.** `PIPELINE.md` and `RUN_LOG.md` hold only stages that are part of the
  pipeline and runs of them. Exploratory diagnostics (searches for lost code, sample scans, trial
  rules) go to `fullscale_pipeline/diagnostics/DIAGNOSTICS_LOG.md`. That folder is kept out of git
  (`.git/info/exclude`) until the user says a diagnostic has become relevant. When one does, promote
  its outcome into PIPELINE.md as a stage or deviation.
- **Touching the RDS directory:** say what is touched, to what extent and why, before doing it.
- Update PIPELINE.md and RUN_LOG.md in the same commit as the change they describe; commit
  messages name the stage IDs. Never write credentials (API keys, passwords) into either file.

## K. Working conventions stated by the project owner (added 2026-09-25)

- **"Add to GitHub" means commit and push.** If the owner does not want a commit or push, they say so directly.
- **Report what you are working on.** During long or multi-step work, say in a line what is running and what the current barrier is, so the
  owner can tell when help or a more powerful model is needed. Silence during long steps is not acceptable.
- **Experiments and tests may be done freely** in the scratch folder or in a separate experiments folder (`fullscale_pipeline/diagnostics/`, not in git)
  without asking, as long as nothing in the main pipeline changes. Changes to pipeline files or outputs are announced first (section J).
- **In this pipeline "blacklist" and "remove" mean the same.** Exploratory diagnostics do not go into the main pipeline record (section J).

- **Never launch agents or subagents without the owner's permission (added 2026-10-06).** This covers the Agent tool (Explore, Plan,
  general-purpose or any other type), workflows, and any other mechanism that starts additional model instances, including during plan
  mode. Ask first, saying what the agent would do and roughly what it would cost. Reason: agents use up the 5-hour usage limit very
  quickly without finishing enough work. Do the work directly with your own tools unless the owner has approved an agent for that task.
- **Reader subagents may not write or run code (added 2026-10-23).** A prompt line "do not run code" was not enough: the Sonnet
  F2 reader of the second reading (RL-181) wrote its answer file with a Python script through the shell (checked in its
  transcript: the script held only its own verdicts and opened no file; reported to the owner). For any reader or checking
  agent: (1) give it only the Read and Write tools (a custom agent definition with a `tools:` list, no Bash); (2) state in
  the prompt "you have no permission to write, create or run code or scripts of any kind; write the answers only with the
  Write tool"; (3) before using its answers, list the tool calls in its transcript and report any breach.
  *Specification of a dedicated reader agent (owner 2026-10-23: document, do not create until needed; propose it when the
  owner asks for reading agents):* file `.claude/agents/blind-reader.md` with frontmatter `name: blind-reader`, a
  description ("reads item files against a rubric and writes one JSONL answer file; no search, no code"),
  `tools: Read, Write` (no Bash, Glob, Grep, Edit, web or agent tools), `model:` the reader model chosen for the check
  (e.g. `sonnet`, `haiku`); body: work only with the files named in the prompt; never open folders, keys or other files;
  never write or run code; one answer line per question in the rubric's format; reply with the counts per verdict.

---

## L. Language (owner, 2026-12-09; one place to look up the wording rules)

1. **No new concepts by default (Occam's razor; extends C10–C11).** Describe a thing with the words that already name it,
   even if the description is longer. Concrete precedent (RL-530): "block author" and "block of a person" were coined for
   "authors with more than two articles" and "the set of all article pairs written by an author with more than two
   articles"; they were retired because the reader then has to map the coined word back onto the plain substance.
2. **Proposing a concept.** If a short name for a long description seems really needed, do not start using it. Put it in a
   **"Proposed concepts"** section at the end of the response: the proposed name, its one-sentence definition, and why
   the plain phrase is not enough. Use it only after the owner accepts it; then add it to GLOSSARY. The section appears
   only when a proposal is made, not in every response.
3. **Concepts from the literature are not new concepts.** A correctly used standard term (identity matrix, Jaccard
   index, empirical p-value, …) is used and defined at first use (C10), with a verified citation where it has an author.
4. **Every comparison names both sides concretely.** Say what is compared with what: which quantity, measured on which
   data (data only / real fits / planted worlds, GLOSSARY term 19), against which reference. Do not compress a comparison
   into a verb whose subject cannot do it (precedent, RL-530: "dimensions 1 and 2 share more authors than four
   overlapping dimensions generate" — "overlapping" was undefined, dimensions do not "generate" authors, and the measured
   quantity was a community pair reconstruction ratio, not a count of shared authors).
5. **Use the agreed terms** in GLOSSARY ("Ties, community links and mixed memberships — terminology", terms 1–19,
   retired terms marked) and the word rules in MEMORY: no "hub", "neighbour", "events" (say "scenarios"); "community
   link" = off-diagonal cell of a core matrix Z^(r), written out in full; "mixed membership" = an entity's loadings on
   several dimensions; communities are latent dimensions, not sets.
   *(Owner, 2026-12-09, RL-539:)* "instead of rebuild, underrebuild, overrebuild we can use underreconstructed or
   overreconstructed" → write "under-reconstructed" / "over-reconstructed" (β < 1 / β > 1); "rebuild" is not used in new text.
   *(Owner, 2026-12-10, RL-541:)* "Relation does not have any values. values belong to relational matrices which we use
   to represent relations" → values, sums and reconstructions are those of the relational matrix X_r (observed) or X̂_r
   (reconstructed), never "of relation r"; β_r is the "community pair reconstruction ratio" (RL-540); GLOSSARY term 6 is
   the "membership-weighted sum for community pair (k, l)" (RL-541). Data cells are ties between entities: say which
   cells a weight selects ("cells joining entities whose profiles combine k and l"), not "tie weight between communities".
   *(Owner, 2026-12-10, RL-545: "I approve the proposed concepts")* "cell" only for a matrix entry, with the matrix named:
   "cell of X_r" (entry x_ij; a tie cell is a non-zero one) or "core-matrix cell Z^(r)_kl". One combination of an ordered
   pair of relational matrices and an unordered community pair, scored once per fit, is a "seesaw comparison (X_r → X_r′,
   {k, l})"; write "84 comparisons" (article×article approach: 14 ordered matrix pairs × 6 community pairs at K 4) and
   "60 comparisons" (author-facet approach: 10 × 6), not "84 cells" / "60 cells". Applies to new text; older records keep
   their wording.
   *(Owner, 2026-12-10, RL-550: "I propose presuming a 2-facet matrix as a default matrix … when we use 'relational matrix'
   we assume 2 different facets. Otherwise we should specify"; "better to have rsubscript1 and rsubscript2 … instead of r and r'")*
   "relational matrix" = two different facets by default; one facet on both sides is always a "same-facet relational
   matrix". Different relational matrices are X_{r1}, X_{r2}, … (never X_r, X_r′); the prime marks only a changed version of
   the same object (U_A′ = U_A S). Seesaw comparison: (X_{r1} → X_{r2}, {k, l}).
6. **Full names, not letter or number labels (owner, 2026-12-09, RL-531):** "we better not use provenance labels. Each of
   them stands for 2 words, so we can use the full 2 words names instead. We too frequently use letter labels for
   approaches or other agenda points." Write "data only / real fits / planted worlds", not (A)/(B)/(C); write what an
   agenda point or explanation is ("the explanation that a few authors bridge dimensions 1 and 2"), not "b2", "R3",
   "W4", "E14". Where a numbered label is decided record vocabulary (approach 1 / 2, stages 0–4, RL numbers, GLOSSARY
   E-entries as pointers), give its descriptive content beside it at first use in each response.
7. **Levels of explanation (owner's draft, 2026-12-09, RL-531; refinements proposed, not decided).** Explanations can
   work at four levels, and may combine them:
   - **mathematical level** — how the mathematical principles used in the model work (functions, operations,
     properties of mathematical objects);
   - **model level** — the processes, step by step with few equations: "within process/function P we have n steps. On
     step 1 we take this object o_i from matrix X_i and multiply it by …";
   - **research level** — connects the abstract, generalisable model (planted worlds, other subsets) to our stage 0–4
     study, whose data were obtained and measured in a very particular way;
   - **theory level** — where many assumptions live and are taken from; rarely touched, kept in mind.
   **Decided refinements (owner, 2026-12-09, RL-532):** (a) mathematical level: trivial derived claims are checked on our
   data or numerically; Lean-based verification only for more complex, less testable claims; recommended order: numerical
   check on random numbers → SymPy identity check → Lean for central, purely mathematical, unpublished claims →
   triangulation (parsimonious) for arguments that mix levels. (b) model level: every explanation says whether it
   describes **the fit** (what the solver does) or what is computed **after the fit** from a finished fit (wording of the
   latter decided RL-533: **measures** = instruments with values (AP, β, seesaw score); **measurements** = procedures
   applying measures after the fit; **interpretation** = what we conclude; "reading" is not used, GLOSSARY term 21). (c) research level has two parts: **measurement**
   (how our data were obtained and weighted; what a number is a number of) and **inference** (what a result allows us to
   say: data source, method vs our data, effect size and noise yardstick). (d) theory level: name an assumption's
   theoretical origin where it enters.
8. **New measures need the owner's approval before use (owner, 2026-12-09, RL-532):** "when you consider a new measure,
   you should firstly receive my approval. Otherwise, I will not understand what you are talking about." This includes
   any operation requiring qualitative judgement (e.g. labelling fitted communities by titles or journals). Propose the
   measure (what is computed, from which data, what it can show), wait for approval, then compute and report.
