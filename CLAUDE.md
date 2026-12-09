# CLAUDE.md — Chunk 13v9: Collective NMF for Heterogeneous Epistemic Communities

> Read this file in full before editing `chunk13v9.py`. It encodes design decisions
> that look like bugs but are not, and it records the open defect register.
>
> **Companion files, read alongside this one:** `FINDINGS.md` — the analytical record
> (what has been measured about the model, refuted hypotheses, open questions; read before
> proposing changes to the loss function, metrics, or interpretation of results) and
> `SESSION_PROTOCOL.md` — standing conditions for diagnostic/patch sessions (standard run
> settings, reporting rules, what's out of scope by default) so prompts don't need to
> re-state them each time. `GLOSSARY.md` — agreed terms and notation for the factorisation (use them; extend
> the glossary when a new concept arises).

---

## 1. Research Purpose

This pipeline runs a **collective non-negative matrix tri-factorisation (NMTF)** over a
star-topology metagraph to discover **heterogeneous epistemic communities** in a
scientometric corpus.

A community is heterogeneous when it spans multiple *facets* — semantic hyperedge levels
(atoms, child hyperedges, parent hyperedges, cousin hyperedges), articles, authors,
journals, and affiliations — and both *domains* (semantic and social). The central research
problem is that unconstrained NMF produces communities dominated by a **single facet**
(e.g. only parent hyperedges) or a **single domain** (e.g. only social relations). Most of
the regularisation machinery in this codebase exists to prevent that.

An agent that optimises reconstruction loss alone will silently undo the sociological
constraints. **Do not treat reconstruction fidelity as the sole objective.**

---

## 2. Pipeline Architecture

Single file, four logical modules, executed top to bottom. There is **no package
structure** — modules are navigational sections, not importable units.

| Module | Owns | Key outputs |
|---|---|---|
| **1. Static Architecture** | Topology, `RELATION_MAP`, all domain constants, data loading, dimension inference, presence masks | `soc_keys`, `sem_keys`, `anchor_keys`, `dimensions`, `clean_data`, `build_presence_masks()` |
| **2. Inner Solver** | PyTorch Adam PGD factorisation, NNDSVD init, multi-hop propagation | `U_final`, `Z_final`, `diagnostics` |
| **3. Meta-Evaluator** | Sociological penalties (collapse, coherence, socio-semantic), Optuna objective | `sociological_penalty`, `objective` callable |
| **4. Master Execution** | Adaptive grid dispatch, Pareto extraction, archiving, stability analysis | `.db` studies, `.pt` tensors, JSON manifests |

Data flow: `Module 1 (load) → Module 2 (fit) → Module 3 (evaluate) → Module 4 (orchestrate)`

`create_optuna_objective`'s `objective(trial)` (Module 3 §5.2) calls `evaluate_complete_solution()`
(Module 3 §5.1) directly rather than re-running the evaluation sequence inline — this is the
*only* place Module 4's archiver (§S4) and stability analysis (§S5) and the Optuna loop all
compute the sociological penalty, closing the loop required by §4.13.

---

## 3. Function Contracts

These boundaries have broken repeatedly. **Verify signatures before changing any of them.**

```python
get_active_facets(config_id)
    -> (soc_keys: list, sem_keys: list, anchor_keys: list)

get_required_facets(soc_keys, sem_keys, anchor_keys=None)
    -> sorted list of FACET names (not relation names)

load_and_validate_data(filepath)
    -> clean_data: dict of {relation_key: scipy_sparse} PLUS key 'dimensions'
       (caller must extract: dimensions = clean_data.get('dimensions'))

build_presence_masks(matrices, soc_keys, sem_keys)
    -> dict[facet -> bool ndarray], True where that entity has >=1 non-zero
       entry in ANY active relation touching its facet (union, not any single
       relation). Must be called fresh per config/slice from the matrices
       actually loaded — never cached or hardcoded. See §11.

run_inner_solver(raw_data, soc_keys, sem_keys, anchor_keys, K,
                 dimensions, params, device, seed_function, ...)
    -> (U_final: dict[facet -> torch.Tensor],
        Z_final: dict[relation -> torch.Tensor],
        diagnostics: dict)

diagnostics keys:
    "math_loss"          float   pure reconstruction loss, pre-regularisation
    "internal_soc_loss"  float   lambda-weighted L1 + Z-offdiag terms
    "loss_history"       list    per-epoch total_loss
    "U_scales"           dict    facet -> np.ndarray shape (K,)
    "converged"          bool    early-stopping flag
    "raw_sparsity_loss"  float   unweighted sparsity_loss (ticket 78)
    "raw_domain_balance_penalty" float unweighted in-loop domain-balance
                                 penalty (ticket 82 E2) — always computed,
                                 nonzero even though its weight
                                 (lambda_domain_balance) defaults to 0.0

evaluate_complete_solution(...)
    -> dict with EXACTLY these keys (all native Python float, see ticket 68;
       "domain_balance_pen"/"mean_dev_k" added ticket 82 E2):
       "collapse_pen", "collapse_score", "coherence_pen",
       "weakest_coherence", "semantic_pen", "domain_balance_pen",
       "mean_dev_k", "sociological_penalty"
    sociological_penalty = collapse_pen + coherence_pen + semantic_pen +
    domain_balance_pen — domain_balance_pen is summed in UNCONDITIONALLY,
    active regardless of the in-loop lambda_domain_balance weight (mirrors
    collapse_pen/coherence_pen, neither of which has an in-loop counterpart).
    Builds presence_masks internally via build_presence_masks() and threads
    them into evaluate_dimensional_collapse / evaluate_socio_semantic_reality
    / evaluate_domain_balance. This is the single source of truth — call it,
    don't reimplement its
    sequence at a new call site (see ticket 69).

    **[SUPERSEDED IN PART — 2026-09-23]** This threading list is stale for
    `evaluate_dimensional_collapse`: current code calls it as
    `evaluate_dimensional_collapse(U_final=U_numpy, Z_final=Z_numpy)` with no
    `presence_masks` argument, and its own inline comment states
    `presence_masks` is VESTIGIAL there ("Frobenius normalisation already
    makes relation-level mass comparable") since the ticket-79/80 rewrite onto
    `Z_scaled`. `presence_masks` is still threaded into
    `evaluate_socio_semantic_reality` and `evaluate_domain_balance` exactly as
    stated. Same fact already corrected at §8's ticket-60 row -- this is that
    same staleness surfacing a second time, here in §3, not yet corrected.

create_optuna_objective(...) -> objective(trial)
    objective returns TUPLE (pure_recon_loss, sociological_penalty)
    Study MUST be created with directions=["minimize", "minimize"]
    objective() internally calls evaluate_complete_solution() — do not
    re-inline the evaluation sequence (ticket 69).
    Sets trial.set_user_attr("converged", bool) and ("epochs_run", int)
    (ticket 75) — a trial that hits the epoch ceiling still RETURNS its
    actual (pure_recon_loss, sociological_penalty), it is only FLAGGED, not
    pruned or penalised. Any downstream consumer of study.best_trials must
    filter on user_attrs["converged"] itself — it is not automatic.
```

---

## 4. Locked Design Decisions

Each of these was reached deliberately. **Do not revert without discussion.**

### 4.1 The Epistemic Boundary (separation of concerns)

Module 2 computes **only differentiable mathematical loss** — Frobenius reconstruction,
L1 sparsity, squared Z off-diagonal penalty. It is **prohibited** from computing
sociological metrics.

*Rationale:* sociological constraints (entropy collapse, topological coherence,
socio-semantic reality) require discontinuous operations — thresholding, boolean masking,
Hungarian assignment — that break autograd graphs. These live strictly in the outer loop
(Modules 3–4) and operate on **detached** tensors.

### 4.2 Penalise `Z_scaled`, never `Z_pos`

The model is scale-invariant: `U_norm @ Z_scaled @ U_norm.T == U_pos @ Z_pos @ U_pos.T`.
Penalising `Z_pos` opens a loophole — Adam inflates `U_raw` and shrinks `Z_pos`, driving
the penalty to zero while the actual cross-community coupling in `Z_scaled` is unchanged.
Penalising `Z_scaled` closes it.

*Known consequence:* effective penalty strength per community pair varies as
`(scale_f1[k1] * scale_f2[k2])²`. This is accepted, not a bug. Monitor it empirically.

### 4.3 REVISED — `U_norm` is useless as a mass measure, and so is `U_scales` (ticket 79)

**This section previously ended with "use `U_scales` for any mass or volume calculation."
That guidance is wrong and has been retracted.** `U_scales` is not a trustworthy mass
measure — it is an undetermined free direction in the loss, proven algebraically and
confirmed empirically. Full derivation and test results: FINDINGS §12.

Summary: multiply column *k* of `U_pos[f]` by any constant *c*, divide the corresponding
row/column of `Z_pos` by *c* in every relation touching *f* — `U_norm`, `Z_scaled`,
`recon_loss`, `sparsity_loss`, and `z_offdiag_loss` are all provably unchanged (verified to
float precision), while `U_scales[f][k]` changes by exactly *c*. Nothing in the current loss
constrains it. Empirically, `U_scales` for the same facet/community varies by a coefficient
of variation up to 1.2 across differently-initialised runs with near-identical `recon_loss`.

**What remains true and usable:** everything about a column's *shape* — `U_norm`, `U_prob`,
the `c_u` collinearity matrix, the L1/L2 ratio — is unaffected by this transformation and
stays valid. Only *facet-level absolute mass* is unrecoverable. See FINDINGS §12 for the
determined/undetermined split.

**What to use instead for community mass:** `|Z_scaled[k,k]|` — the Frobenius norm of
community *k*'s within-community rank-1 term for a given *relation* (not facet). This
quantity is provably unchanged under the same transformation that moves `U_scales` (it is
not, however, invariant under general rotational indeterminacy — §1 — or under per-relation
permutation — FINDINGS §14 — both of which remain separately open). It is comparable across
relations because every input matrix is Frobenius-normalised to `‖X‖²=1`. Mass becomes
relation-level, not facet-level; see FINDINGS §13 for how domain balance and the collapse
check need to be re-derived on this basis, and for how to handle anchor relations (which
touch both domains) without double-counting the `art` hub.

### 4.4 REVISED — Collapse check formula rests on an undetermined quantity, and its
threshold does not express its own stated target (ticket 79, ticket 80)

The formula as implemented: community mass = `Σ_f (U_scales[f][k] / √N_f)`, normalised
across K, then normalised Shannon entropy, penalised below `ENTROPY_THRESHOLD = 0.60`.

**Two independent problems, not yet fixed in code:**

1. **The mass input is `U_scales`, which §4.3 above shows is undetermined.** Measured
   directly: computing this same mass three ways (raw `U_scales`, `×√N_f`, and the direct
   L1 sum `U_scales × ‖U_norm‖₁`) gave three qualitatively different domain-balance
   measurements for the same converged model (FINDINGS §13). The collapse check's *entropy
   verdict specifically* happened to be insensitive to which of the three was used
   (entropy stayed ≥0.93 under all three, in all 6 configs) — but that robustness is
   coincidental to this particular use, not evidence the underlying quantity is sound.

2. **The stated target ("no single community should hold more than ~0.6 of total mass")
   does not correspond to `ENTROPY_THRESHOLD = 0.60`.** Normalised entropy is not a
   monotone function of max-share, and the correspondence is K-dependent:
   - At K=2, a 60% max-share distribution has entropy ≈0.97; the 0.60 threshold instead
     fires only around 86% max-share.
   - At K=4, 60% max-share gives entropy ≈0.80; the 0.60 threshold fires around 75% max-share.
   - Two distributions with identical max-share (e.g. (0.6,0.13,0.13,0.13) vs
     (0.6,0.4,0,0), both max-share 0.6) give entropy 0.80 vs 0.49 — the check would treat
     them oppositely despite equal dominance by the stated criterion.
   A direct max-share formulation (`penalty on max(mass_k)/Σmass_k` exceeding 0.60,
   analogous to `MAX_MONOPOLY`'s formula) would express the target without the K-dependence
   or the non-monotonicity. Not yet implemented — the mass-input problem (point 1) should be
   resolved first, since a corrected threshold applied to an undetermined input gains nothing.

**IMPLEMENTED (tickets 79/80, FINDINGS §17).** `evaluate_dimensional_collapse` no longer
takes `U_scales_out` at all — it computes mass from `Z_scaled` (relation-level, corrected
for label permutation where confidently warranted — see ticket 82) and penalizes on
`max_share` directly, the max-share reformulation named below as the candidate fix. Both
points below are historical record of the diagnosis; the code they describe is superseded.

**Empirical consequence, measured across the full grid before this fix (ticket 81, see
below):** `collapse_pen` was **exactly 0.0 in all 12 tested cells** (C1–C6 × K∈{2,4},
production settings, `lambda_l1=0`, `lambda_z_offdiag=0.05`) — entropy never dropped below
0.808 anywhere in the grid, nowhere near the 0.60 floor regardless of which of the two
problems above was responsible. See ticket 81. **Post-fix (FINDINGS §17): `collapse_pen`
now fires on 2 of 12 cells** (`C1/K=2`, `C6/K=2`, both barely over the max-share ceiling) —
the first time either half of `sociological_penalty` has fired at all in this pipeline's
history.

*Ticket 60 (superseded detail, kept for history):* `N_f` was changed to the **live** entity
count (`build_presence_masks()`) rather than the raw facet dimension. That fix is still
correct and still applied — it addressed a real distortion (dead entities from the other
time slice deflating a facet's apparent mass) — but it is a correction to a formula whose
core input (`U_scales`) has since been shown to be undetermined regardless. Kept in place;
superseded as "the fix" by the larger finding above.

### 4.5 Penalties are squared, not linear

`penalty = (max(0, threshold - actual) / threshold) ** 2`

Lenient on minor threshold violations, strict on major ones. This is a deliberate deviation
from the original linear plan.

### 4.6 K is fixed per Optuna study

`pure_recon_loss` decreases monotonically with K. Allowing Optuna to tune K would bias it
toward large K for capacity reasons alone. One study per K; comparison across K happens via
hypervolume in Module 4's scout phase.

**[UPDATE 2026-10-14]** Confirmed on every archived trial: best and median `math_loss` fall with K in all 12
config/run series of v9.2 and v9.4 (`chunk13_execution/k_loss_by_K.py`). How to choose K instead (out-of-sample fit
with stability as the gate, not hypervolume; no depenalising of high K) is discussed, not decided:
`plans/ticket107-m1-chunk12v3-design.md` §6.

*Ticket 59 update:* `K_LIST` is `[2, 3, 4, 5, 6]`, not `[5, 8, 10, 12, 15]`. T1 has ~3,300
total non-zero observations (§11); K=15 gave ~19 free parameters per observation, and C1's
sole anchor `M_Parent_Art` (160×25, 63 non-zeros) asked `svds` for more components
(`k_svd=min(15,24)=15`) than the matrix's rank supports, with `k_svd == K` so the padding
branch never triggered.

### 4.7 Optuna tunes physics only

Optuna draws `lambda_l1` and `lambda_z_offdiag`. It is **barred** from tuning
`ENTROPY_THRESHOLD`, `TARGET_COHERENCE`, or `MAX_MONOPOLY` — otherwise a trial can "succeed"
by moving the goalposts rather than finding better structure.

### 4.8 REVERSED — clamp projection, not softplus reparameterisation (ticket 74)

**This section previously locked in the opposite decision.** It said: parameters live
unconstrained in ℝ as `U_raw`/`Z_raw`, positivity comes from `F.softplus()` in the forward
pass, because that preserves Adam's momentum, which hard clamping (`tensor.clamp_(min=1e-7)`)
was assumed to destroy. **That assumption was tried, measured, and failed for this loss
surface.** Recording the finding here — not just flipping the line — so nobody reintroduces
softplus on the same reasoning without re-running the test below first.

**What went wrong:** softplus's gradient is `sigmoid(raw)` — strictly less than 1
everywhere, and vanishingly small for the small positive values this pipeline's
NNDSVD/multi-hop-propagation init actually produces (most facets start with 70-90% of
entries at `raw ≈ -9.2`, where `sigmoid(-9.2) ≈ 1e-4`). That attenuation dominated whatever
momentum-coherence benefit motivated the original choice. Diagnosed on C6/K=4/lr=0.01/
λ_l1=0.01/λ_z=0.05 (§8 ticket 74):

- `U`'s community loadings never differentiated — the median row's max-community loading
  (`auth` facet, `U_prob` row-max) sat at *exactly* the uniform-over-K baseline (0.25) at
  epoch 0 and only crept to 0.262 after 400 epochs.
- `recon_loss` dropped from init (~9.8-10.2) toward a "near-zero-overlap" trivial floor
  (~0.96) and stalled there — not from vanishing gradients in aggregate (epoch-0 tensor-level
  grad norms were 0.14-1.4, healthy) but because the *individual* floor-heavy entries
  couldn't move.
- Isolated against two other suspects first, both ruled out: the (separately real and
  separately fixed, ticket 73) unnormalized L1 term — λ_l1=0 alone only reached recon_loss
  0.956, barely off the floor; and missing NNDSVDar stabilization noise (v7 had a
  `noise = np.random.rand(*U.shape) * (avg/10 + 1e-4)` lift that v9 had dropped) — restoring
  it broke initial symmetry (median row-max jumped to 0.43 at epoch 0) but the *training-time*
  differentiation still didn't happen (0.429→0.428→0.427 over 400 epochs), and recon_loss was
  unchanged (0.961 vs 0.956).
- **Decisive test:** re-ran the identical loop — same init (including the NNDSVDar noise),
  same scale-invariance normalization, same mean-normalized L1, same joint-anchor SVD — with
  the *only* change being parameters held directly positive (`U_pos = U_raw`, no softplus)
  and `tensor.clamp_(min=1e-7)` after every `optimizer.step()`, matching v7/v8:

  | | softplus (was current) | clamp (v7/v8-style) |
  |---|---|---|
  | recon_loss @ epoch 0 | 10.20 | 10.19 |
  | recon_loss @ epoch 100 | 1.46 | 0.92 |
  | recon_loss @ epoch 399 | 0.96 (plateaued) | **0.80 — still descending** |
  | `auth` `U_prob` row-max p50 @ epoch 0 | 0.429 | 0.433 |
  | `auth` `U_prob` row-max p50 @ epoch 399 | 0.427 (frozen) | **0.539 (moved during training)** |

  Normalization held constant, both criteria for "softplus is the cause" were met
  (recon_loss meaningfully below the softplus plateau, and p50 actually moving during
  training, not just at init). Confirmed via a second, independent path: monkeypatching
  `inverse_softplus_np` to identity and reusing the real (fixed) init function directly,
  then re-running the real `run_inner_solver` end-to-end for cross-check — same result to
  three decimal places.

**Current implementation:** `initialize_tucker_adapted_nndsvd_and_propagate` returns
positive-valued leaf tensors directly (no `inverse_softplus_np` conversion).
`run_inner_solver` sets `U_pos = U_raw`, `Z_pos = Z_raw` (identity — no `F.softplus`), and
clamps every `U_raw`/`Z_raw` tensor to `min=1e-7` in-place, both immediately after init and
after every `optimizer.step()`. `inverse_softplus_np()` itself is left defined (dead code,
harmless) in case a future investigation wants it back — but do not wire it back in without
re-running this test.

**Kept, verified independent of this question:** the joint-anchor SVD (ticket 64), the
restored NNDSVDar stabilization noise (ticket 74, still belongs regardless of positivity
scheme), the mean-normalized L1 (ticket 73), and the forward-pass scale-invariance
normalization (§4.2-§4.4) — none of these were touched by the softplus→clamp change, and
the decisive test explicitly held all of them constant to isolate the one variable.

### 4.9 Deterministic facet sorting (stacking guardrail)

Facet lists must come from `get_required_facets()`, which returns `sorted(list(...))`.
**Never iterate a raw `set()`.** Module 4 Section 5 vertically stacks facet tensors for
Hungarian alignment and Jensen–Shannon divergence; unordered iteration produces
non-deterministic tensor geometry across seeds and catastrophic alignment failure.

### 4.10 Dynamic geometric discovery (self-healing topology)

Module 1 derives `dimensions` by querying `.shape` on the incoming SciPy matrices, with
assertion checks for cross-relation consistency. Do **not** hardcode dimensions or trust
upstream metadata dictionaries.

*Ticket 63 confirmation:* this is not a fallback — it is the **only** live code path.
chunk12's output pickles never contain a `'dimensions'` key at all (see §11). Do not add
logic that assumes the key might be present; do not "simplify" by removing the
auto-discovery branch.

### 4.11 `CORE_THRESHOLD` is retired

Section 4A originally thresholded articles at 0.75 to identify "core articles". It now uses
**continuous probabilistic message passing** — `W_art = U_prob['art'][:, k]` propagated
backward through the active topology. The constant is intentionally absent.

### 4.12 Multi-objective Pareto, not scalarised meta-loss

The objective returns `(pure_recon_loss, sociological_penalty)` as a 2-tuple, optimised by
`NSGAIISampler`. **[NOTE 2026-10-02, FINDINGS §32]** With one tuned parameter this is random
search in practice: NSGA-II's mutation probability is 1/n_params = 1, so every inherited value is
redrawn at random and trial scores never steer sampling. Kept by owner decision; it becomes a real
evolutionary search once two or more parameters are tuned. Lambda weights (`LAMBDA_COLLAPSE` etc.) were removed from the aggregation —
the three penalties sum unweighted into `sociological_penalty`. See open ticket 35.

> **[SUPERSEDED IN PART — corrected 2026-09-22 against the code, not rewritten.] The sum has
> FOUR terms, not three, as of ticket 82 E2.** `domain_balance_pen` was added and is summed in
> unconditionally: `sociological_penalty = collapse_pen + coherence_pen + socio_semantic_pen +
> domain_balance_pen` (`chunk13v9.py` ~line 1521, verified directly). See §4.17 for the full
> analysis, including why the fourth term does not simply restore three independent axes
> (FINDINGS §25: `domain_balance_pen`'s input carries no signal about true domain balance on
> this corpus). Ticket 35 itself — whether lambda weights should be reintroduced into the
> aggregation — is unaffected by this correction and remains open and deliberate.

### 4.13 Post-hoc sociological recomputation (the reproducibility Δ)

Module 4's extraction (S4) and stability (S5) sections must **recompute** the sociological
penalty by passing freshly generated `U_final` and `Z_final` through
`evaluate_complete_solution()`. They must never reuse Optuna's archived `trial.values[1]`
for a newly generated seed.

*Rationale:* Module 2 returns **only mathematical** diagnostics — per §4.1, it computes no
sociological metrics at all. `diagnostics` has no sociological key. If Module 4 falls back
on a cached Optuna score for a fresh seed, the reproducibility Δ and the sociological
variance both evaluate to exactly `0.0`, and the stability analysis reports perfect
sociological reproducibility for every model — a failure that looks like success.

**Closed (ticket 52):** S5 now captures `Z_final` (was discarded as `_`) and calls
`evaluate_complete_solution()` per seed, reading `evaluation["sociological_penalty"]`.

**Closed (ticket 69):** the Optuna objective itself (§5.2) was found to independently
re-derive the same penalty via an inlined copy of §5.1's sequence, and was doing so on raw
torch tensors instead of the detached numpy arrays `evaluate_complete_solution()` converts
internally — a `TypeError` on every trial once upstream bugs stopped masking it. `objective()`
now calls `evaluate_complete_solution()` directly. One evaluation sequence, one conversion
path, shared by the Optuna loop, §S4, and §S5 — the divergence risk this section warns about
is now structurally impossible, not just policed by convention.

### 4.14 Hypervolume must operate on a Pareto-filtered front

Current implementation uses `optuna._hypervolume.compute_hypervolume(pts, ref_point)`, fed
from `study.best_trials` — which is already Optuna's Pareto front, so filtering is satisfied
by construction and no action is needed today.

**[SUPERSEDED IN PART — 2026-09-23, ticket 75]** `pts` is no longer fed directly from
`study.best_trials`: `run_adaptive_grid`'s Scout/Deep-Dive hypervolume calc (M4 §S2/S3) now
first filters to `converged_trials = [t for t in study.best_trials if
t.user_attrs.get("converged", False)]` (ticket 75) and builds `pts` from that filtered list.
This doesn't change the conclusion above -- a converged-only subset of a Pareto front is
still mutually non-dominated, so "filtering is satisfied by construction" still holds --
only the described data-flow detail (unfiltered `study.best_trials`) is stale.

**Conditional guard:** if the hypervolume routine is ever replaced with a hand-rolled
sweep-line (e.g. to escape the private-API dependency), that implementation **must** perform
strict Pareto extraction before computing area. A sweep across unfiltered trial history
integrates dominated points into the coordinate boundaries and corrupts the result.

**Closed (ticket 47 regression):** the call site had regressed to the pre-4.9 `WFG` class
pattern — `compute_hypervolume().compute(pts, ref_point)` — which calls the function with
zero arguments before chaining `.compute(...)` on the result. `compute_hypervolume` is a
plain function (verified via `inspect.signature` against the installed `optuna==4.9.0`:
`compute_hypervolume(loss_vals, reference_point, assume_pareto=False) -> float`). Fixed to
the direct call shown above, matching this section.

### 4.15 C1's single-anchor weakness is a finding, not a bug

C1's sole anchor (`M_Parent_Art`, 63 non-zeros) roots its entire semantic initialisation
tree at one weak SVD, and it will underperform C2/C5/C6 in scout-phase hypervolume. **Do
not** add special-casing, extra regularisation, or init tricks to compensate. Comparing
configurations and eliminating weak ones on this toy corpus, before scaling to the full
22k-article corpus, is the point of the C1–C6 grid — not something to engineer around. See
§9.

### 4.16 Strict determinism (no `warn_only`) + forced single-threading (tickets 43, 76)

`set_seeds()` now calls `torch.set_num_threads(1)` before anything else, and calls
`torch.use_deterministic_algorithms(True)` **without** `warn_only=True`. Both changed
together, in the same patch session, verified separately:

- **Single-threading** (ticket 76) is the confirmed fix for run-to-run non-determinism at a
  fixed `MASTER_SEED` — traced to non-associative multi-threaded BLAS/OMP reduction order,
  not to anything in this pipeline's own code. Repeated identical-seed runs are bit-identical
  once single-threaded (zero max diff across the full loss history).
- **Strict `use_deterministic_algorithms`** (ticket 43) was tested independently — a real
  C6/K=4/50-epoch fit completed with no exception — before being adopted. Do not assume this
  generalizes to GPU: this environment has no CUDA (`DEVICE` is always `cpu` on the
  login/incline nodes used for development), so only the CPU op path has been exercised. If a
  future compute-node GPU run raises `RuntimeError: ... does not have a deterministic
  implementation`, that is a real, not-yet-seen failure mode — revert to `warn_only=True` for
  GPU runs specifically rather than assuming the CPU test covers it.

`submit_chunk13v9.sh`'s thread-binding exports (`OMP_NUM_THREADS=1` etc.) must stay in sync
with `set_num_threads(1)` — an environment that requests more threads than the code will use
is harmless, but one that requests fewer than the code assumes is not tested and shouldn't be
assumed safe.

---

### 4.17 `sociological_penalty` is currently one term wearing three names (ticket 81)

> **[UPDATED 2026-09-30, ticket 90]** `coherence_pen` and `domain_balance_pen` now enter the
> sum through weights `COHERENCE_PEN_WEIGHT` and `DOMAIN_BALANCE_PEN_WEIGHT`, both set to
> `0.0`: `sociological_penalty = collapse_pen + 0·coherence_pen + semantic_pen + 0·domain_balance_pen`.
> Both are still computed and logged. Re-evaluate the weights at 22k scale.

> **[SUPERSEDED IN PART — corrected 2026-09-22 against the code, not rewritten, so the
> original diagnosis stays visible.] The sum has FOUR terms, not three.** Ticket 82 E2 added
> `domain_balance_pen`, summed in unconditionally: `sociological_penalty = collapse_pen +
> coherence_pen + socio_semantic_pen + domain_balance_pen` (`chunk13v9.py` ~line 1521,
> verified directly). The "one term wearing three names" framing below therefore describes
> the pre-E2 state. It is not simply repaired by adding a fourth name: FINDINGS §25 finds
> `domain_balance_pen`'s input carries no signal about true domain balance on this corpus, so
> the axis is now `semantic_pen` plus a term whose informativeness is itself in question. The
> measurements below (all-12-cells zeros, the stated ranges) remain accurate as measurements.
>
> **[SUPERSEDED IN PART, ADDITIONALLY — corrected 2026-09-22 against FINDINGS §17 and this
> file's own §8 ticket-81 register row.] `collapse_pen` is no longer always 0.0 either.**
> Tickets 79/80 (§4.4, FINDINGS §17) rewrote `evaluate_dimensional_collapse` on
> `Z_scaled`/max-share; post-fix, `collapse_pen` fires on 2 of the same 12 cells (`C1/K=2`,
> `C6/K=2`, both barely over the 0.60 max-share ceiling) — no longer always 0.0. §8's own
> register row for ticket 81 already records this as "Partially superseded." `coherence_pen`
> is untouched by that fix and remains exactly 0.0 in all 12 cells — still open. So "remain
> accurate as measurements" (previous sentence) applies to the historical pre-79/80-fix
> numbers quoted below, and to `coherence_pen`'s current behavior — not to `collapse_pen`'s
> current live behavior. Read the "Practical consequence" and "Not yet acted on" paragraphs
> below with that in mind; they predate this fix.**

`sociological_penalty = collapse_pen + coherence_pen + semantic_pen`. Measured across the
full grid (C1–C6 × K∈{2,4}, production settings): `collapse_pen` and `coherence_pen` are
**exactly 0.0 in all 12 cells**. `sociological_penalty == semantic_pen` bit-for-bit
everywhere tested.

This is not because the underlying quantities are constant — `normalized_entropy` varies
0.808–0.995 across cells, and `weakest_mean` (coherence's input) varies 0.744–1.000 — it is
because both thresholds (`ENTROPY_THRESHOLD=0.60`, `TARGET_COHERENCE=0.50`) sit well below
where any production fit in this grid ever lands. Closest approach to either floor across
all 12 cells: `weakest_mean=0.744` vs a `0.50` floor. Neither term has been observed to fire
even once.

**Practical consequence:** Optuna's second Pareto axis has effectively been `semantic_pen`
alone (range 0.054–0.132 across the grid — itself a narrow band) for as long as this grid has
been run. `coherence_pen` is additionally reading `weakest_mean`, which §1/FINDINGS §1
establishes is gauge-dependent (anchor Z diagonals, pinned by SVD initialisation) — so even
if its threshold were recalibrated to fire, what it would be firing on is not yet trustworthy.
`collapse_pen`'s input (`U_scales`-based mass) is undetermined per §4.3 above.

**Not yet acted on.** Redesigning this is a decision, not a bug fix — see FINDINGS §15 for
the full analysis and the options under consideration (relation-level mass via `Z_scaled`,
splitting `semantic_pen`'s Part A/B to see if the axis is really just Part A, a max-share
reformulation of collapse per §4.4).

### 4.18 Per-community domain balance — mechanism IMPLEMENTED (E2), its input now in
question (E3); ticket 82

> **HOW TO READ THIS SECTION (added 2026-09-22).** It was written as a design document when
> nothing was implemented, and the "IMPLEMENTED" blocks (E2, then E3) were appended beneath
> without revising the original text. Three claims in the design narrative below —
> "v9 currently has no per-community domain-balance mechanism at all", "not yet implemented
> in code", and the `Z_scaled`-based outer-loop bullet — are **historical, not current**, and
> each is flagged in place. **The current state is:** both mechanisms exist in
> `chunk13v9.py`; the in-loop weight is `0.0`; the outer-loop `evaluate_domain_balance` is
> `U_prob`-based (NOT `Z_scaled`) and is summed into `sociological_penalty` unconditionally;
> and per FINDINGS §25 the quantity it reads carries no signal about true domain balance on
> this corpus, though the formula itself is correct. Read E2 and E3 at the end of this
> section before acting on anything in the design narrative.

The 50/50 `alpha` weighting in Module 2 (§ recon_loss construction) balances the *global*
contribution of the social and semantic domains to reconstruction loss. It does **not**
constrain any individual community — a solution where community 1 is entirely semantic and
community 2 entirely social satisfies the global 50/50 split perfectly while producing
communities that are not heterogeneous at all, which contradicts §1's stated research goal.

v8 had a per-community mechanism, `binding_penalty`, computed inside Module 2 (differentiable,
not an outer-loop score):
```python
soc_vol = sum(‖U[f][:,r]‖₂ / √N_f  for f in exclusive_soc)
sem_vol = sum(‖U[f][:,r]‖₂ / √N_f  for f in exclusive_sem)
binding_penalty += (soc_vol/num_soc - sem_vol/num_sem) ** 2
```
This was lost in the rewrite that introduced softplus (§4.8) and was not restored alongside
the other regressions from that rewrite (Frobenius normalisation, alpha weighting,
initialisation). **v9 currently has no per-community domain-balance mechanism at all.**
**[HISTORICAL — false since ticket 82 E2. v9 has two: an in-loop differentiable term in
`run_inner_solver` (weight `lambda_domain_balance`, default `0.0`) and the outer-loop
`evaluate_domain_balance`. Kept as the record of the state this design responded to.]**

**No longer blocked — unblocked by recognizing domain as a FACET property, not a relation
property (design session, not yet implemented in code; full reasoning in FINDINGS §13's
update).** **[HISTORICAL — "not yet implemented in code" was true when written; both halves
are implemented, see E2 below.]** v8's relation-level framing (and the naive `U_scales/√N_f` port of it) forced an
ill-posed question for anchor relations: is `M_Child_Art` "social" or "semantic"? It touches
`art` (a bibliographic entity) and `core_child_he` (a semantic hyperedge) simultaneously.
**There is no such thing as a mixed facet, though** — `art` is unambiguously social (same
kind of entity as `auth`/`journ`/`affil`); it only *looks* ambiguous because it participates
in both `S_` and `M_` relations. A facet-level formulation never has to answer the ill-posed
relation-level question, and **supersedes the `0.5/n_anchors` candidate fix** — verified
directly (all 6 configs, `RELATION_MAP`): `art` has exactly 2 non-anchor relations
(`S_Art_Auth`, `S_Art_Journ`) in *every* config regardless of anchor count, so a facet-level
profile is structurally comparable across single- and dual-anchor configs without any
anchor-count correction at all.

**Design settled, both mechanisms following the existing `z_offdiag_loss`(in-loop)/
`collapse_pen`(outer-loop) architectural pattern:**
- **In-loop (differentiable):** per community `k`, `soc_k`/`sem_k` = weighted mean over active
  facets in that domain of `U_prob[f][:,k]`'s mean over LIVE entities (ticket 60 masking
  required — dead entities sit at the clamp floor and normalize to ≈uniform `1/K`, diluting
  every community toward the null); `r_k = soc_k/(soc_k+sem_k+eps)`; penalty
  `mean_k(max(0, |r_k-0.5| - TOL)²)`. **Verified trap, not a hypothetical:** `U_norm`'s columns
  have unit L2 norm by construction (`U_scales[f] = ‖col‖₂`, `U_norm = u/U_scales`, chunk13v9.py
  ~589-591) — porting v8's `‖U[:,r]‖₂` formula onto `U_norm` directly would be gauge-safe and
  differentiable, but **identically constant (≡1)**, penalizing nothing. `U_prob` (which varies
  per row) is the correct substitute, not `U_norm` column norms.
- **Outer-loop (`Z_scaled`-based, mirrors `collapse_pen`'s construction):** **[SUPERSEDED —
  DO NOT BUILD THIS. The shipped `evaluate_domain_balance` is `U_prob`-based, not
  `Z_scaled`-based; its signature is `evaluate_domain_balance(U_prob, presence_masks, tol)`.
  A `Z_scaled` version of exactly this idea was tested and found EXPLOITABLE via ticket 79's
  gauge freedom — its proxy improved 30-40× while real membership imbalance worsened in 3 of
  12 cells (see E2 below and FINDINGS §22). This bullet is the rejected draft, kept so the
  rejection is legible.]** per relation,
  production's own `_relation_community_share` (§17); each relation's share vector credited to
  *both* facets it touches (a true statement, not double-counting); anchor relations are
  **included** (reverses an earlier draft of this design) — excluding them would make the
  measure blind to exactly the social↔semantic binding a heterogeneous community shows up
  through, and would violate §4.15's "do not special-case for anchor count" rule. Anchor
  sensitivity (measurement with vs. without anchors) is measured, not assumed away — see below.

**Weighting decision (equal-per-facet vs. live-entity-count) — resolved in favor of
entity-count weighting**, reversing an initial lean toward the codebase's equal-weighting
convention. Two independent arguments converged: (1) only entity weighting is mathematically
a true population-mass share — it is algebraically identical to pooling every live entity in
the domain and taking one grand mean of `U_prob[:,k]`, whereas equal-per-facet weighting
discards absolute headcount by construction (an average of per-facet-type proportions, not a
sum-comparable mass); this is the standard "proportional vs. equal allocation" distinction
from stratified sampling, and the mechanism's target (domain-level balance) is the
population-level question proportional allocation answers. (2) **Decisive for the in-loop term
specifically:** the gradient of `soc_k` w.r.t. one entity's `U_prob` row is `1/N_f` under equal
weighting (facet-size-dependent — in T1, an `auth` entity's leverage is ~1/23rd a `journ`
entity's) but a uniform `1/N_domain` under entity weighting, regardless of facet. Equal
weighting would let the optimizer satisfy the penalty cheaply by reshuffling small facets while
leaving `auth` (the dominant facet by population) essentially untouched — a self-inflicted
version of the Problem 2 gaming lesson, not a hypothetical.

**E1 measurement (diagnostic-only, `diagnostic_scripts/domain_balance_measurement.py`,
`diagnostic_blocks.py` 1.12.0) answers the "unanswerable" question below — GO.** Equal-weighted
pilot: mean `dev_k` (deviation from `r_k=0.5`) ≈0.08 both slices, no consistent direction
(26/25/25 social/semantic/balanced split), ~31-32% of communities exceed a 40/60 band. **Now
re-tabulated with entity weighting as primary (FINDINGS §13's D2 update)** — materially
larger and directionally skewed: mean `dev_k` 0.13 (T1) / 0.13 (T2) in `u_prob` space, 57-62%
of communities exceed a 40/60 band, and the direction is no longer even (28 semantic-leaning
vs 17 social-leaning of 45 skewed, pooled). Traced to composition, not noise alone: `auth` is
~75% of the entity-weighted social pool in both slices (confirmed `soc_k` tracks `auth`'s own
raw profile to within mean `0.08`/max `0.16`), while no single semantic facet exceeds ~32% —
entity weighting collapses the social-side measurement from an average of 4 facets down to
effectively 1, which mechanically raises variance on top of whatever real skew exists.
**`TOL` (D3) is now decided: `0.15` for the toy corpus.** Set from a genuine measured noise
floor, not the entity-weighted spread directly (which conflates real imbalance with the
variance-loss effect above, as flagged). A multi-seed reproducibility test (refit the same
cell 5× varying only the seed, Hungarian-align communities across seeds via production's own
§S5 alignment code, measure how much `r_k` moves for the *same* community) found the noise
floor's median across the full grid is `0.144` — comparable to or larger than the `dev_k`
signal itself (median `0.112`); paired community-by-community, only 46% of communities have
`dev_k` exceeding their own noise SD at all, only 13% exceed 2×. `TOL=0.15` sits just above
that median. **Explicitly a toy-corpus value, flagged for re-estimation at 22k-article
scale.** Full derivation, the noise-floor methodology, and the per-config breakdown: FINDINGS
§21. **Re-derived on post-08-27-fix data (tickets 86/87 Stage 0e): verdict held, `TOL`
kept at `0.15`.** Both the noise floor and the `dev_k` signal shrank on the post-fix data
(noise median 0.144→0.120, `dev_k` median 0.112→0.093) — the margin between `TOL` and the
noise median widened, not narrowed, and the fraction of communities whose imbalance clears
their own noise floor dropped at every multiple tested (46%→36% at 1×, 13%→4.8% at 2×) —
if anything more of the apparent signal reads as noise now, reinforcing the original
caution. Deliberately not re-tuned upward toward the new p90 either — see FINDINGS §21 for
why. Re-run scripts, no code changed.

**E2 — IMPLEMENTED (both in-loop and outer-loop; "Path B"), weight fixed at `0.0` for the
toy corpus. Full evidence: FINDINGS §22.** Both mechanisms are now real code in
`chunk13v9.py`, not diagnostic-only:

- **In-loop** (`run_inner_solver`): `lambda_domain_balance = params.get('lambda_domain_balance',
  0.0)` — read the same way `lambda_l1` is post-ticket-78, **not** in Optuna's search space.
  The differentiable term itself (`FACET_DOMAIN`-grouped, entity-weighted, live-masked
  `U_prob` means → `r_k` → squared dead-band past `DOMAIN_BALANCE_TOL=0.15`) is computed every
  epoch regardless and exposed unweighted as `diagnostics["raw_domain_balance_penalty"]`
  (mirrors `raw_sparsity_loss`).
- **Outer-loop** (`evaluate_complete_solution`, Module 3): a **new** function,
  `evaluate_domain_balance`, computes the same formula post-hoc on the final `U_prob` and is
  summed into `sociological_penalty` **unconditionally** — this already changes Optuna's
  second Pareto axis today, independent of the in-loop weight, the same architecture
  `collapse_pen`/`coherence_pen` already use (neither has an in-loop counterpart either).

**Why `U_prob`, not `Z_scaled`, for both halves — a concrete, measured reason, not just a
preference.** A separate, pre-existing exploratory script already in `diagnostic_blocks.py`
(`make_domain_balance_penalty_torch`, undated, found this session while building E2) tested a
`Z_scaled`-based version of this same idea and found it **exploitable**: its own optimized
proxy (`mass_tvd`) improved 30-40× in every one of 12 tested cells while the real
`U_prob`-based membership imbalance (`mem_tvd`) got **worse** in 3 of 12 — the optimizer was
gaming `Z_scaled`'s undetermined `U_scales` gauge freedom (ticket 79), not fixing real
imbalance. `U_prob` is proven immune to that exact freedom, and this was reconfirmed
directly: the new `evaluate_domain_balance`'s output matched the independently-built
diagnostic pipeline to ~8 significant figures on a real fit.

**Why the weight is `0.0`, not some nonzero value — measured, not guessed, and not merely
"conservative."** The formula's raw magnitude was measured on real baseline fits first (the
same first step ticket 77 used for `lambda_l1`) — it does not transfer cleanly: because the
term is a dead-band (0 below TOL, unlike `mean_sparsity`'s always-positive value), 5 of 12
baseline fits gave an **exact** 0.0, making a `lambda_l1`-style range derivation ill-defined.
Testing across weight ∈ {0.5,1,2,5,20,50,200,400} (including a rescaled higher-exponent
variant), both `chunk12` and `chunk12v2` data, multiple pilot cells, multi-seed: **only 1 of
20 (weight/power/cell) combinations tested produced a shift exceeding its own paired
seed-noise floor**, and `weight=5` caused real non-convergence (down to 1/5 seeds converging
in one cell) at a loss-magnitude fraction (~2.7% of `math_loss`) a naive derivation would not
have flagged as risky. Full numbers, all tables: FINDINGS §22.

**E3 — `dev_k` CARRIES NO SIGNAL ABOUT TRUE DOMAIN BALANCE ON THIS CORPUS (negative result,
FINDINGS §25). The FORMULA IS NOT AT FAULT — the input is.** An audit of all three
implementations found them correct and mutually consistent (in-loop torch / outer-loop numpy
/ `diagnostic_blocks` agree to 7.5e-10 on `C6/K=4/T1`), and gauge-invariant as designed
(`mean_dev_k` moves by exactly 0.00e+00 under ticket 79's transformation). The fault is that
the fitted community assignments these functions read do not identify the communities that
generated the data, which originates in corpus sparsity, upstream of `chunk13v9.py`
altogether. Do not read the below as "the measure is invalid"; read it as "a faithful reading
of an input that does not identify the communities."

A planted-structure test (synthetic
data carrying this corpus's exact degree sequence and weight distribution, passed through the
real `run_inner_solver`; 180 fits) finds `dev_k` **flat with respect to the truth it is meant
to measure**: a world whose communities are exactly balanced by construction reports mean
`dev_k` ≈ 0.103, a world containing a 70/30 community reports ≈ 0.096, and a world containing
a **90/10** community reports ≈ 0.101. Detection of a genuinely mono-domain community, against
the balanced arm's own 95th percentile, is 6–22% — at or barely above the 5% false-positive
rate. On T1, 56–67% of *perfectly balanced* synthetic worlds report more imbalance than the
real T1 data does.

**Mechanism:** the fitted communities do not correspond to the planted ones. Hungarian-matched
recovery accuracy is 0.31 (social) / 0.39 (semantic) at K=4 against a 0.25 chance level, and
0.38 / 0.45 at K=3 against 0.33 — even when 90% of generated ties are within-community.
Degree sparsity is the background condition: live-entity total degree has median 2, and
**44–45% of live entities have a total degree of exactly 1** (verified — the minimum over
live entities is 1; degree 0 cannot occur, since "live" is defined as having at least one
non-zero entry), rising to 50–55% among social entities. Degree alone is *not* claimed as the
mechanism: recovery by degree bucket is non-monotone and reverses between cells, and the
recovery metric is argmax-based, a crude instrument against this model's soft partition. The
consistent signal is the domain asymmetry, not a degree law. Fitted
sharpness is 0.81 (social) / 0.82 (semantic) — the model is equally *and spuriously* confident
in both domains, which is also why an earlier post-hoc null (sharpness-based, the user's
original hypothesis) found nothing: sharpness is equal between domains, and equally
uninformative.

**Direct consequences, not yet acted on in code:** (1) `evaluate_domain_balance` is summed
into `sociological_penalty` unconditionally and therefore shapes Optuna's second Pareto axis
*today*, on a quantity this test says does not track what it names — the in-loop weight being
0.0 does not protect against that; (2) an outer-loop veto on "obviously broken" communities
cannot be built on `dev_k` (a 90/10 community is caught 6–22% of the time); the parallel
candidate measurement community *mass* (`max_share`) is a different quantity and is untested — a
planted test for it is proposed, not run. **Limitations, stated because they bound the
claim:** ties are degree- and weight-preserving but not motif-preserving (real co-authorship
cliques are not reproduced), one model seed, three configs, K∈{3,4}. Re-derive at 22k-article
scale, where the degree sparsity driving the failure should ease substantially.

### 4.19 Sparsity term (`lambda_l1`) fixed to 0.0 for the toy corpus (ticket 78)

See ticket 78 in §8 and FINDINGS §6 for the full evidence. Summary: the term as implemented
penalises *column* concentration (few entities per community) rather than *row* concentration
(few communities per entity, the actual "hairball" concern), and at every tested weight in its
(now-superseded) widened range it evacuated row mass rather than concentrating it, while the
hairball it exists to prevent does not occur at `lambda_l1=0` on this corpus. Fixed at `0.0`,
removed from Optuna's search space, `sparsity_loss` itself still computed and exposed in
diagnostics for observability. **Explicitly a toy-corpus decision** — re-test at 22k articles
using the L1/L2 per-row ratio (not `U_prob` row-max) as the detector.

---

### 4.20 Permutation correction is read-time, inside `evaluate_complete_solution` —
not a physical mutation of `U`/`Z` (tickets 79/80/82, FINDINGS §17)

`_hungarian_relabel_relation` and `_relation_community_share` (Module 3 §2) correct a
relation's diagonal measurement for mass-computation purposes only, at evaluation time. They do
**not** mutate `U_final`/`Z_final` in place.

*Prior art, and why this session diverged from it:* `chunk13v3.py`/`chunk13v4.py` had a
working mechanism (`identify_leaf_nodes`, `diagnose_leaf_Z`, `correct_all_leaf_nodes`) that
physically relabeled `U`'s columns and `Z`'s axis right after fitting, so every downstream
consumer saw the corrected labeling automatically. That approach was considered and rejected
for two reasons: (1) it alters the saved tensors from what the optimizer actually produced —
anyone later re-deriving `recon_loss`, or running the FINDINGS §8 reconstruction-space
coherence metric, or auditing the raw fit for any other reason, would need to separately know
a correction was silently applied upstream; (2) it was called immediately after fitting,
straddling §4.1's locked boundary — Hungarian assignment is a discontinuous operation
required to live in the outer loop (Module 3/4), not inside Module 2's fitting stage.

*The alternative risk — "every future consumer must remember to apply the correction" — is
closed structurally, not by convention.* `evaluate_complete_solution()` is already, per
ticket 69, the mandatory single entry point every consumer (Optuna's objective, the §S4
archiver, the §S5 stability analysis) must call rather than reimplement. The permutation
correction lives inside it (via `evaluate_dimensional_collapse`), so no caller has a
legitimate path to `Z_scaled[k,k]`-based mass without passing through the function that
corrects it first — the same guarantee that already prevents the sociological-penalty
computation from silently diverging across call sites.

**Do not revert to physical mutation without re-opening this discussion.** If a future need
arises for every consumer to see corrected labels without calling
`evaluate_complete_solution` (e.g. a raw diagnostic dump), add a *separate*, explicitly-named
function for that — do not fold it back into the fitting stage.

### 4.21 chunk12 relation-weighting extension — scoped briefing for design work (ticket 84,
**Phases 1-4 executed on the toy corpus — see §8 ticket 84 for the full result.** The
section below is kept as the historical design briefing, with two factual corrections
inline where the original briefing turned out to be wrong once checked against code — not
rewritten, so the record of what was corrected and why stays visible.)

**This section exists specifically to be read before starting design work on ticket 84** —
whether to extend chunk12's relation weighting beyond `S_Art_Auth` (log-damped) and the 3
anchor relations (`M_Parent_Art`/`M_Child_Art`/`M_Cousin_Art`, tf-idf weighted) to the
currently-unweighted `S_Art_Journ` and the 5 grammar relations. **Read in this order before
proposing a design:**

1. **This section**, for the decisions already settled below.
2. **§11** ("chunk12 Facts") for the upstream data-generator context this all sits inside —
   global-vs-slice-specific indexing, why `art` differs in dimension across T1/T2, and the
   existing mega-hub-damping precedent (ticket 63) this proposal extends.
3. **FINDINGS §21**'s "chunk12 relation weighting" subsection (the bottom third) — the full
   evidentiary record: the degree-concentration table, the exact log-damping formula verified
   against real data (and the total-mass-vs-per-tie distinction, which matters for the design
   goal below), and the tf-idf correction (only the 3 anchor relations are idf-weighted, not
   all `M_*` relations — a mistake made and corrected earlier in that same session, worth not
   repeating).
4. **`chunk12.py`**, the `compile_slice`/`build_*_csr` functions directly (roughly lines
   270-345 as of this writing) — read the actual code, not just the summary, since any new
   formula needs to slot into this same function family.

**Motivating design goal, stated directly by the user, driving the formula choice:** avoid
communities built around a single high-degree entity (concretely: a many-author article
should not, on the strength of that one article, pull all of its co-authors strongly into one
community). This is **already** what `S_Art_Auth`'s log-damping does, and it does it
specifically through the **per-tie weight reduction** (a co-author's individual tie to a
65-author article is weighted ~5× less than a co-author's tie to a 6-author article; see
FINDINGS §21 for the exact numbers) — not primarily through the total-row-mass compression,
which is a secondary effect. **Any new weighting formula for the grammar relations must be
checked for this same per-tie property, not just for "does the total degree-skew shrink."**
A formula that only compresses total mass while leaving per-tie weight roughly flat would not
actually serve the stated goal.

**Two different mechanisms for two different relation groups, already distinguished in
FINDINGS §21 — do not default to applying the same formula to both:**
- `S_Art_Journ`: extend the *existing* anchor tf-idf formula (`log1p(tf)·idf`) — its column
  skew (some journals carry far more of the corpus than others) is literally the same
  document-frequency phenomenon the anchor formula already measures, just for a different
  facet. ~~Low risk, no new mechanism.~~ **[CORRECTED, ticket 84 design pass — this claim
  was checked and found wrong]:** the existing anchor formula keys idf on the *row*
  (`build_anchor_csr`, `idf_dict.get(r)`), but `S_Art_Journ`'s journal is the *column* — a
  column-keyed variant, and it needs `dfreq_global['journ']`, which is never collected today.
  **Deferred out of this ticket's scope entirely** (D4), not implemented.
- The 5 grammar relations (`M_Atom_Child`, `M_Child_Parent`, `M_Fringe_Cousin`,
  `M_Cousin_Parent`, `M_Cousin_Child`): tf-idf does not transfer cleanly — there is no
  document/article concept inside a pure semantic-hierarchy edge. The natural analog is
  `S_Art_Auth`'s own degree-based log-damping, not idf. `M_Atom_Child` is the priority case
  (worst measured skew in the whole topology, FINDINGS §21's table). **[UPDATE, ticket 84
  D8]: not all 5 got it.** Split by what the row entity *is*: `M_Atom_Child`/`M_Fringe_Cousin`
  (atom-rooted — degree there is a direct ubiquity signal, the same structural argument as
  `S_Art_Auth`) damped; `M_Child_Parent`/`M_Cousin_Parent` (hyperedge-rooted — recurrence
  there plausibly reflects genuine cross-cutting synthesis, not noise) left untouched;
  `M_Cousin_Child` damped on a separate, bespoke justification (row degree there measures
  *context genericness* for the interpretation layer, checked directly against real
  `dummy_cousin`/`cousin_he` data, not the ubiquity argument the other two use).

**Now decided (was "explicitly NOT yet decided" in the original briefing):** damping
constant is `log2` verbatim, not tuned — the corpus's idf resolution (2-17 distinct values)
and its own measured noise floor (FINDINGS §21) rule out adjudicating an exponent on this
data (D3). Scope is the 3-relation split above, not "worst 1-2" (D8). The
joint-anchor-SVD/Frobenius-normalization interaction was traced exactly: `M_Atom_Child`'s
row-rescaling is annihilated by Step 3's row-normalization in all 6 configs (verified by
tracing control flow, not assumed), so this change acts almost entirely through the training
loss, not initialization. **§9 validation: NOT performed as originally framed** — see D5
below; both design passes concluded the mechanism (a row-scale change) cannot address §9 (a
row-*shape* limitation), and §9 remains open, unresolved, in §9 below regardless of this
ticket's outcome.

**Cost, stated plainly so it is weighed, not discovered mid-implementation:** `chunk12.py` is
the data-generation layer beneath every cached fit and empirical number in this file and
FINDINGS.md — E1's domain-balance numbers, the noise floor just measured, the interference
decomposition, all of it. Changing relation weighting here invalidates that cache and
requires re-deriving those numbers on the new data. This is a substantially larger blast
radius than any `chunk13v9.py`-level change made so far this project — closer to a
corpus-level decision than a tuning change. **Recommended split, matching how ticket 82 was
run: this design/scoping phase with Opus (the interacting choices above, and the re-derivation
cost, need architectural judgment before code is written); implementation + re-running the
existing FINDINGS test battery against the new data with Sonnet (high effort) once the design
is settled.** **Followed as recommended** — Opus ran the design pass (D1-D8), Sonnet ran
Phases 1-4. See §8 ticket 84 for the executed result.

**Open design question for the 22k rebuild of chunk12 — idf vs. shared meaning (added
2026-09-24, flagged by the user for revisiting when the 22k analogue of `chunk12v2.py` is
built; a theory decision, not resolved).** The three anchor relations (`M_Parent_Art`,
`M_Child_Art`, `M_Cousin_Art`) are weighted `log1p(tf) · idf`, with
`idf = ln(N/(df+1)) + 1` (`chunk12.py`, `idf_global` and `build_anchor_csr`) — sublinear tf
times a smoothed idf that differs from sklearn's `smooth_idf` by ~1/N. **On the toy corpus it
is nearly inert**: N=61; df=1 for 99% / 88% / 86% of parent / child / cousin hyperedges;
tf=1 for 92–99% of anchor ties (measured from the decoders pickle and the T1/T2 matrices).
**At 22k it becomes a strong lever**: idf spans ≈1 to ≈10.3, and because it scales a whole
row and the loss is squared error, a row's influence goes as idf² — a df≈N row keeps ~0.9%
of a df=1 row's loss weight, a df=10,000 row 3.0% (classic idf: 0%, 0.6%). Frobenius
normalization removes only the global scale, not this relative pattern.

**The tension.** (a) idf discounts widely shared semantic elements, but under the
sociosemantic framework in use (Roth/Basov, extended to heterogeneous communities) widely
shared associations are candidates for *shared meaning*. (b) It stacks on the §9 "Shared
semantics" limitation, where NMF's winner-takes-all tendency plus the `z_offdiag` penalty
already disfavour ubiquitous elements. (c) It conflicts with the hub-avoidance goal of this
ticket (above, and D8), which pushes the other way. (d) Separately, classic idf is maximal for
df=1 elements, which appear in one article and cannot link two articles. **Which side wins is
a theory decision, not a technical one.** Candidate variants, none tested: no idf; the
current form; a df floor or a bell-shaped weight. Test with the seed-stability harness
(§10, model-quality item 2). Illustration: `audit_workdir/tfidf_comparison.png` (script beside
it).

### 4.22 "Ghost communities" (ticket 86) — a low-mass community definition, validated as
measurable, phenomenon confirmed real and structural, no mechanism yet (diagnostic-only)

**Definition (user's, from a discussion external to this project's own record): a community
is a candidate "ghost" primarily by very low share of the model's total reconstructed mass.**
Domain skew and facet concentration are secondary, descriptive properties of a low-mass
community, not part of the definition — measured below to often be *absent* even when a
community is low-mass, which is exactly why the user's own framing keeps them secondary.

**Mass measure: `community_share`, already computed (unexposed) inside
`evaluate_dimensional_collapse`** — the full length-K vector `max_share`/`collapse_pen` are
drawn from, per-relation shares (`_relation_community_share`) averaged and renormalised.
Validated directly for the two specific risks this design is exposed to, not assumed safe:
**exactly gauge-invariant** under ticket 79's transformation (compensated case moved it by at
most 4.5e-8, the same order as ordinary float32 round-off; an uncompensated control moved it
by 0.06–0.24, confirming the test has real teeth) and **unaffected by dead-entity
contamination** (zeroing dead rows changed it by exactly 0.0 in every cell tested, explained
by dead-row magnitudes sitting 5+ orders of magnitude below live-row values). Two older,
separate limitations of anything built on `Z_scaled` are **not** closed by this: general
rotational indeterminacy (§1) and per-relation permutation beyond the Hungarian correction's
trust (FINDINGS §14) — both remain open, and FINDINGS §18's existing evidence that blending
freedom is essentially absent covers only K∈{3,4}, T1 — this ticket's grid is wider
(K∈{2..6}, T1/T2, both `chunk12`/`chunk12v2` data) and that check has not yet been extended
to match.

**Measured: a flat percentage-of-total-mass threshold (the user's own original candidate,
2%) never fires anywhere — 0 of 240 community-slots across the full C1–C6 × K∈{2..6} × T1/T2
grid, either data version.** A `K`-relative threshold (share below `0.5×` or `0.25×` the
"fair share" `1/K`) does fire, rising with K (0/12 cells at K=2 to 7/12 at K=6, `0.5/K`
threshold) — and 3 cells show **two** simultaneous low-mass communities, confirming multiple
ghosts per cell are real, not hypothetical. Reproduces closely under `chunk12v2` data at
matching configs/K (not surprising for the ones examined in depth, since v2 only reweights 3
grammar relations that don't touch the facets driving this). **Re-derived 2026-09-22 (ticket
88 forced a full cache invalidation): verdict held on every count above.** The denominator
was itself wrong before this correction — 240, not 300, though the flat-threshold fire count
was already exactly 0 either way; the 0/12→7/12 progression and the 3-cell multi-ghost finding
both hold on the refreshed grid, same cells, values shifted ≤0.017 absolute (within §21's
established noise floor). One convergence flip disclosed, not consequential: FINDINGS §23.

**Root-cause investigation found a structural, universal property of `S_Art_Auth`
(article-author ties), plus a config-specific, non-universal secondary cause:**

- `S_Art_Auth`'s within-community diagonal mass concentrates on far fewer than K communities
  **in every one of the 6 configs, at every K from 2 to 6, both slices, both data
  versions** — top-2 share averages 0.77–1.00 against a fair share of 0.33–1.00 depending on
  K. Not ghost-specific; a general property of this relation, most likely (not yet proven)
  because it has only 218–258 total non-zero ties (§11) — too little data to differentiate
  more than ~2 communities' worth of author-article pattern.
- **`auth`/`affil` collinearity (FINDINGS §4, now extended past its previous K≤4 ceiling to
  K=6) explains this in `C1` specifically (mutual collinearity 0.70–0.82, both data
  versions) but not in `C3` (collinearity ≤0.011 in every version tested)** — the same
  overall symptom (low share) has at least two distinct causes across configs, confirmed by
  an independent affiliation-removal pilot: excluding `S_Auth_Affil` from the fit entirely
  measurably improved `C1`'s `S_Art_Auth` resolution and lowered its collinearity, but left
  `C3`'s ghost community at nearly the same share, same community index, essentially
  unchanged.
- A "mega-author-count paper drives the winning communities" hypothesis was tested directly
  (article degree vs. winner-community loading, all 6 configs, K=6, both slices) and **not
  supported** — correlations mostly weak/non-significant, the one significant result runs
  opposite to the hypothesis.
- Flagged communities are usually **not** content-starved on the article side — in 4 of 6
  cells checked, at least one flagged community has a top-2 (often the single strongest)
  article-side membership in the whole fit; the deficit is specifically that this doesn't
  translate into `S_Art_Auth` diagonal mass, pointing at the author side, not the article
  side.
- **Loss-weight sensitivity checked, not assumed:** outer-loop penalties cannot confound
  this (structurally excluded from training, §4.1). `lambda_z_offdiag` does — collinearity
  magnitude is materially inflated by it (C1: 0.263 at λz=0 → 0.699 at 0.05 → 0.865 at 0.5),
  though the qualitative C1-vs-C3 ordering and the `S_Art_Auth` concentration finding itself
  both survive at every tested `λz`. Single-seed, 2-cell check — not a full sweep.

**No mechanism (in-loop or outer-loop) has been designed.** This ticket is diagnostic-only
throughout, deliberately, matching how tickets 82/84 were sequenced. **Not yet done:** the
full affiliation-removal grid (user-requested, all 6 configs × K∈{2..6} × both data
versions, only a 2-cell pilot exists); extending the rotation-feasibility (§18) and
permutation-conflict (FINDINGS §14) checks to this ticket's wider K/slice/data-version grid
(both currently stop at K∈{3,4}/K∈{2,4}, T1 only); a seed-noise floor for `community_share`
(needed before any single cell's "ghost" verdict can be trusted against ordinary run-to-run
variation, the same discipline `TOL` went through, ticket 82 D3). Full evidence, every table,
every script: FINDINGS §23.

### 4.23 Ticket 84 D4 follow-up — journal-resolution false negatives found and mostly
fixed; zero effect on this toy corpus's fitted data; a process-safety incident

**A follow-up to D4 (§4.21) found the original journal-repository resolver had a real bug:
it checked a candidate's `primary_location` only, never its full `locations` list.**
Confirmed directly against T5's OpenAlex record, which lists JMLR as a non-primary
location. Of 6 well-known ML papers checked in the "49 unresolved" bucket, 5 remain
genuinely unresolved after the fix — their OpenAlex records really do list only arXiv, a
data-coverage gap the fix cannot close — and 1 (T5) now resolves correctly. Two further
self-caught bugs during the fix: the repository check only recognized 4 named IDs (missed
PubMed and DROPS, both now found and excluded via OpenAlex's own `type=="repository"` field
generally, not a hardcoded ID list); and one title in `articles.csv` contained a literal
`\n` (backslash + letter n, not a real newline) that broke exact-phrase search for that one
article specifically.

**A `venue_type` column was added to `articles.csv` for all 121 articles** (one OpenAlex
Sources lookup per unique journal, not per article), and a persisted, growing reference
(`toy_large/known_repository_sources.json`, 6 entries) now backs `chunk12.py`'s/
`chunk12v2.py`'s `REPO_JOURNAL_IDS` — both files load it at runtime instead of a hardcoded
4-ID literal. **Scoped explicitly to what this corpus has encountered, not a claim about
OpenAlex's complete repository universe** — flagged directly after an early presentation
risked being read that way.

**Both files rebuilt; the fix has zero effect on the fitted matrices.** Full null-rebuild
check: every relation, every map, `journal_meta` — byte-identical before/after, both slices,
both versions. Traced why: none of the 3 corrected articles are part of this corpus's
61-article valid cross-section (`chunk12.py`'s own `meta_set ∩ edge_set ∩ sqlite_set`
filter) — all 3 fail `sqlite_set` membership (absent from `corpus_curated.sqlite`)
regardless of journal.

**Traced further, on request: why.** All 3 have real abstracts (`corpus_text.csv`) and were
successfully graphbrain-parsed (`corpus_raw.sqlite`, 17 sentences total across the 3). Every
one of those 17 sentences failed `postprocessing_4h.py`'s `extract_dual_matrices()`
core-structure requirement — a real, structural filter result, not a parsing or
text-availability failure. Also found: `corpus_curated.sqlite` was built by
`postprocessing_4h.py`; a corrected version, `7.5postprocessing_4hbased_correct.py`, exists
but is dated a day later and was never used to rebuild the production curated database —
untested whether its corrections would change this outcome.

**Process-safety incident, fully recovered:** isolating `postprocessing_4h.py`'s function
definitions by `exec()`-ing everything before its `# EXECUTION` marker inadvertently
triggered a module-level purge of `corpus_curated.sqlite` that lives *before* that marker.
Destroyed, then recovered byte-for-byte from a NAS daily snapshot
(`Reynolds_HUM_NFS_28days_2026-08-04`), verified against the pre-incident state (177
`source_core` edges, 66 articles). No data lost. New standing rule added,
`SESSION_PROTOCOL.md` §E — see there.

Full evidence, every table, every script: FINDINGS §24.

### 4.24 Dual-track stability mechanism (Track A / Track B) — what they measure, how,
and why two tracks (`_pair_tracks`, Module 4 §S5)

Two independent fits of the same (config, K) at different seeds produce `U_norm` tables with
no relationship between their community *column indices* — fit 1's column 0 has no reason to
mean the same community as fit 2's column 0. Nothing can be compared until the columns are
*relabeled* to line up. Both tracks do that relabeling the same way (Hungarian assignment,
`scipy.optimize.linear_sum_assignment`) but then score the result differently — that scoring
difference, not the relabeling, is what actually makes them diverge.

**Worked example** (K=2 communities; facet `art` = 3 articles, facet `auth` = 2 authors, the
second one dead). Each facet is one table per fit: **rows = that facet's entities, columns =
the K communities**, entry = that entity's raw membership mass in that community.

Fit 1, `art`: `[[8,2],[1,9],[5,5]]`. Fit 2, `art`: `[[1.5,7.5],[8.5,1.2],[4.8,5.1]]` — same
real pattern (article 1 mostly one community, article 2 mostly the other, article 3 even),
just under swapped column labels: fit 1's column 0 is fit 2's column 1. Fit 1, `auth`:
`[[6,4],[0,0]]` (author 2 is a zero row, dead). Fit 2, `auth`: `[[3.8,6.1],[0.1,0]]`.

**Step 1 — stack every facet's table into one, for relabeling only.** `np.vstack` puts the
`auth` table directly under the `art` table: the result has 3+2=5 rows (every entity from
every facet, one after another) and still only K=2 columns — nothing is added column-wise,
rows are just concatenated. This pooled table is used *only* to decide one relabeling for the
*whole model at once* — community 0 must mean the same thing in `art` and in `auth`
simultaneously, so the decision can't be made separately per facet (that could relabel `art`
one way and `auth` a conflicting way).

**Step 2 — compare columns against columns in that pooled table, and solve for the best
one-to-one relabeling.** A K×K table of "how different would fit 1's column k1 and fit 2's
column k2 be, if paired" is built, then `linear_sum_assignment` picks the pairing (one fit-2
column per fit-1 column) with the lowest total difference across all K pairs at once — not
column-by-column greedily, which could assign two fit-1 columns to the same fit-2 column.
**The two tracks disagree about what "different" means here**, each producing its own K×K
table and its own solved pairing:
- **Track A**: rescale each column of the pooled table to sum to 1 (`col_normalize` — column
  k becomes "how community k's mass is spread across these 5 entities"), then Jensen-Shannon
  distance between columns.
- **Track B**: 1 − cosine similarity between the pooled columns. (`col_normalize` is skipped
  here, but — checked directly, not assumed — it would not have changed this cost matrix:
  cosine similarity is scale-invariant, so cosine on raw columns and on `col_normalize`'s
  rescaled columns comes out identical to float precision. The two tracks can still pick
  different permutations, but that's because Jensen-Shannon and cosine are genuinely
  different measures of "different," not because one rescales and the other doesn't.)

  In the worked example both land on the same answer here: fit 1's community 0 ↔ fit 2's
  column 1, fit 1's community 1 ↔ fit 2's column 0 — the swap is correctly detected.

**Step 3 — go back to the original, un-stacked, per-facet tables and score entity by entity.**
The pooled table's only job was Step 2; scoring happens facet by facet on the real tables,
with fit 2's columns now reordered according to whichever pairing that track solved.
- **Track A**: rescale *each row* (each entity) of a facet's table to sum to 1
  (`row_normalize` — entity i becomes "how its own mass splits across the K communities"),
  then take the Jensen-Shannon distance between fit 1's row and fit 2's relabeled row, for
  that same entity. Track A's score for the facet = 1 − the mean of this distance over *every*
  entity, dead or thriving, each counted the same. In the worked example: article rows score
  0.977 (fit 1's `[0.8,0.2]` vs. fit 2's relabeled `[0.83,0.17]` for article 1, and similarly
  close for the other two) — but the author facet scores only 0.762, dragged down entirely by
  the dead author: `row_normalize` has no real signal for a `[0,0]` row, so it substitutes the
  maximally-uncertain fallback `[0.5,0.5]`, while fit 2's merely near-zero `[0.1,0]` reads as a
  confident `[1,0]` once rescaled — two numbers that are both noise, compared as if they meant
  something, and they disagree.
- **Track B**: plain cosine similarity between fit 1's row and fit 2's relabeled row for each
  entity, then average across entities *weighted by that entity's row sum in fit 1* — its
  total raw membership mass. **Precisely where "raw" matters, and where it doesn't**: cosine
  similarity is scale-invariant (verified directly — `cosine(A,B)` on raw rows and on
  `row_normalize(A)`/`row_normalize(B)` gave identical values to full float precision), so
  rescaling a row before comparing it would not have changed a single one of these
  per-entity numbers. What raw rows are actually needed for is the *weight* in the next step
  — row-normalizing first would make every live row's sum trivially 1, destroying "weighted
  by how much mass this entity really carries" as a concept, and would also replace a dead
  `[0,0]` row with `row_normalize`'s uniform `[0.5,0.5]` fallback before the weight could ever
  zero it out. Articles again score high (0.999: real mass, real agreement). The dead author
  has row sum 0 in fit 1, so its weight is 0 — it contributes nothing, and the author facet
  scores 0.9995, essentially just author 1.

That is the actual substance of the difference, demonstrated rather than asserted: **Track A
gives a dead or barely-engaged entity a full vote, so its two near-meaningless numbers still
have to "agree" between fits; Track B gives that same entity no vote at all.** Neither
treatment is wrong — they answer different questions ("does everything agree" vs. "does
everything that actually carries mass agree") — which is why both are kept rather than one
being picked, and why FINDINGS §28 finds them diverging on a real, non-negligible fraction of
models (Pearson r=0.75, not 1.0; the largest single gap +0.137).

**Step 3 as equations.** For one facet with N entities and K communities, after Step 2 has
already reordered fit 2's columns (so $U_2'$ below already has fit 1's column labels):

Track A, per entity $i$: $p_i = \text{row\_normalize}(U_1)_i$, $q_i = \text{row\_normalize}(U_2')_i$
— each a length-K distribution for the *same* entity $i$, one per fit (a zero row becomes the
uniform guess $[1/K,\dots,1/K]$, never left undefined). Their Jensen-Shannon distance,
$\text{JS}(p_i,q_i)=\sqrt{\tfrac12\text{KL}(p_i\|m_i)+\tfrac12\text{KL}(q_i\|m_i)}$ with
$m_i=\tfrac12(p_i+q_i)$ (scipy's natural-log convention — the source of the ≈0.17 non-zero
floor between unrelated distributions), is then averaged, unweighted, over every entity:
$\text{TrackA}_{\text{facet}} = 1-\frac1N\sum_{i=1}^N \text{JS}(p_i,q_i)$.

Track B, per entity $i$: $u_i=(U_1)_i$, $v_i=(U_2')_i$ — the same raw rows ($\cos$ is
scale-invariant, so $\cos(u_i,v_i)$ would be unchanged by row-normalizing first; nothing
about this step requires "raw" specifically). $\cos(u_i,v_i)=\dfrac{u_i\cdot v_i}{\lVert
u_i\rVert\lVert v_i\rVert}$, and $w_i=\sum_{k=1}^K (U_1)_{i,k}$ (entity $i$'s total raw mass
in fit 1, used only as a weight below — *this* is where "raw" is required: row-normalizing
first would make every live $w_i=1$ by construction). $\text{TrackB}_{\text{facet}} = \dfrac{\sum_i w_i\cos(u_i,v_i)}{\sum_i w_i}$
— an entity with $w_i=0$ (the dead author above) contributes nothing to the sum.

Both tracks' model-level scores are the plain, unweighted mean of
$\text{TrackA}_{\text{facet}}$ / $\text{TrackB}_{\text{facet}}$ across every active facet —
articles get their own facet score, so do authors, affiliations, atoms, etc., each from its
own independent run of Steps 1–3, and the model-level number is just the mean of those
facet numbers, one vote per facet regardless of how many entities it has or how much mass
they carry. This is what lets one number speak for the *whole* model rather than for
whichever facet happens to have the most rows: the factorization shares one K-dimensional
community space across every facet at once, so the model is only genuinely stable if that
shared structure holds up for every kind of entity it describes, not just the largest one.
An unweighted mean of facet scores (rather than pooling every entity from every facet into
one giant average) is specifically what stops a large facet like articles from drowning out
a small one like journals — a model that reproduces well for articles but falls apart for
authors should not read as "stable" merely because there are far more articles than authors.

**Both tracks are entity-level comparisons throughout, never community-level** — "community"
only exists as the column index used to line up one entity's same-numbered membership entry
across the two fits, both before scoring (the relabeling) and during it (which column of each
row to compare). (An earlier description of Track B as community-level was wrong; corrected
in FINDINGS §28/§30.)

**The relabeling (Step 2) is solved separately for every pair of seeds, never once
globally.** A model with 10 stability seeds has C(10,2)=45 pairs; `run_dual_track_stability_
analysis` loops `for i, j in itertools.combinations(range(n_conv), 2)` and calls
`_pair_tracks(fits[i], fits[j], ...)` fresh each time — a brand-new Steps 1–3 run, including
its own Hungarian solve, with no memory of any other pair's relabeling. The model's reported
Track A/B is the plain mean over all 45 independently-matched pairs.

**Chance level, not 0, is the right floor for both tracks** (ticket 95, FINDINGS §30): a
natural-log Jensen-Shannon distance alone already sits well above 0 between two *unrelated*
distributions, so a raw score can look artificially reassuring. Estimated inside that same
loop, right after each pair's real score: for pair (i, j), build a **shuffled copy of fit
j** — for each facet independently, randomly permute which row sits at which index
(`fits[j]["U"][f][rng.permutation(...)]`), so the same set of row vectors and the same
column sums (each community's overall size/shape in fit j) are preserved, but which specific
entity each row belongs to is destroyed. Run the *exact same* Steps 1–3 between the real fit
i and this scrambled fit j, giving one "chance" sample; collect one such sample per pair (45
total), then take their mean and max. If Track A or B still scored high against the
scrambled version, that could only be the metric rewarding overall resemblance between the
two fits' community sizes/shapes, not genuine entity-level correspondence — so clearing that
ceiling (ticket 91's qualification rule, `select_models.py`) is what shows the real score
reflects actual agreement about which entity sits where, not just aggregate shape.

**Rows, never columns — verified, not just reasoned.** Shuffling fit j's *columns* instead
would be the wrong operation, and not just a weaker one: Step 2 already searches over every
possible column reordering of fit j to find the best match, so a column-shuffled "chance"
pair is just another arbitrary column order for Hungarian matching to undo — it always
recovers the same entity-to-entity comparison as the unshuffled pair, regardless of how good
or bad the real agreement is. Checked directly (synthetic 60-entity, K=4 test, same entities
and true communities in both fits, fit 2's columns in an arbitrary order to start):
column-shuffling fit 2 further and re-matching gave **the identical score to four decimal
places** (Track A 0.8883, Track B 0.9967, both times) — a completely uninformative test, by
construction. Row-shuffling the same fit 2 and re-matching collapsed both tracks (Track A
0.5204, Track B 0.4222): Hungarian matching has no mechanism to fix row order, only column
order, so this is the one operation that actually destroys entity correspondence while
leaving each community's aggregate size/shape intact — which is what a chance floor needs to
represent.

**Reading the scores (FINDINGS §32).** Track A ranges from about 0.17 to 1, Track B from 0 to 1.
A scale-free measurement is the chance-adjusted score (real − chance)/(1 − chance). Per facet, the
model-level number hides large differences: in the C2 and C6 K=4 knee models, 72–84% of articles,
journals and child/cousin hyperedges keep their main community across seeds (chance 24–34%), parent
hyperedges 63–77%, authors and affiliations 45–53%, and words (core and fringe atoms) barely above chance, with Track B at or below
it. `chunk13_execution/stability_calibration/facet_stability.py` computes this for any archived model.

### 4.25 Temporal prior (v10, ticket 105) — DESIGN DECIDED 2026-10-06, NOT YET BUILT OR TESTED

> Everything below is the design and the reasoning behind it. Claims about how the prior behaves
> are expectations to be checked by the tests named at the end, not results. When results come
> in, they are added with dated notes; this text stays.

**What is being built.** `chunk13v10.py` (a copy of v9.4; `chunk13v9.py` stays as it is) fits
slice T2 with a soft prior towards the T1 model, as planned in §10. The source is Lin, Sun,
Sundaram, Kelliher, Castro and Konuru (2011), *Community discovery via metagraph factorization*,
ACM TKDD 5(3), article 17, §6 "Time evolving extension" (MFT).

**What the article does.** At time t it minimises
(1−α)·Σ_r D(X_r ‖ model) + α·[D(z_{t−1} ‖ z) + Σ_q D(U^(q)_{t−1} ‖ U^(q))]:
- D is generalised KL; U^(q) holds p(entity | community), with columns summing to 1; z holds
  p(community).
- The previous model works as Dirichlet pseudo-counts.
- α was chosen by how well the model predicts the next period (best roughly 0.2–0.4).
- K is fixed over time (its own Open Issue 4). Facets keep the same entities, and no explicit
  community matching is needed.

**Owner decisions (2026-10-06).**
- **The number of communities is free in T2.** T2 searches K 2–5. T1 and T2 communities are
  matched one-to-one only where the match beats chance; the rest stay unmatched, so emergence
  and dissolution can show in the number of communities.
- **The prior comes from the selected T1 knee model of each config** (`select_models.py` output
  of the v9.4 run).
- **The prior acts on entity membership, not on community profiles.** This is the main
  departure from the article. It is explained next.

**The choice: entity membership, not community profile.**
- The article's prior pulls each community's profile, p(entity | community), towards the
  previous period's. Our prior instead pulls each *persisting* entity's membership,
  p(community | entity), towards its T1 membership.
- A persisting entity is one that is live in both slices and engaged in the T1 model.
- Membership is read as weighted membership (ticket 100). This is the same quantity the
  article uses to *report* memberships: p(k|i) ∝ p(i|k)·p(k), its §5.2.1.
- The profile form was rejected for four reasons:
  1. **It would hold back emergence.** A T2 community built from new entities has almost no
     profile over persisting ones. A profile prior would force that noise to imitate some T1
     community.
  2. **It would penalise growth.** Profile columns sum to 1, so new members joining an old
     community take probability from its persisting members and raise the penalty.
  3. **It depends on how each slice's ties are weighted.** Damping is computed per slice (ticket
     84 D7), so the same entity's weights differ between slices. Membership is row-normalised,
     which cancels this.
  4. **It needs extra choices when K differs.** With different K in T1 and T2, profiles cannot be
     compared without them. Memberships only need the community matching.

**Does departing from the article break the mathematics? No, but three things change.**
1. **No convergence guarantee is lost.** The article's proof that the cost never increases
   (Theorem 2) relies on its KL data term and its multiplicative updates. v9.4 uses neither:
   it has a squared-error data term, Adam, clamping and an empirical stopping rule.
2. **The meaning of the weight changes.** With a squared-error data term the prior is a
   regulariser, not a Dirichlet prior. Its weight `LAMBDA_TEMPORAL` is not the article's α, and
   has no pseudo-count meaning. It is fixed by calibration, not by Optuna (§4.7). Optuna's
   objectives would always prefer weight 0.
3. **The article's z-prior has no counterpart.** Community sizes, new entities, and community
   mass on T2-only entities are unconstrained. That is what keeps emergence free.

One rule must be kept from the article: the direction of the divergence, D(prior ‖ current).
- In this direction, zero prior mass on a new T2 community costs nothing directly.
- In the reverse direction, the penalty would be infinite whenever T2 gives an entity
  membership the prior lacks. That would forbid emergence and break the partial matching.

**What is measured in which space.**

| Space | What lives there | Used by |
|---|---|---|
| Reconstruction (data) space: entries of X_r and of U_norm·Z_scaled·U_normᵀ | squared residual (`math_loss`); community mass shares from the diagonal of Z_scaled | training loss, Optuna's first axis, collapse check |
| Parameter (factor) space: U_norm (unit-norm columns, determined); `U_scales` (undetermined, ticket 79); Z_scaled | community direction over a facet's entities; `U_prob` | Track A/B stability; Z off-diagonal penalty |
| Weighted membership (ticket 100): U_norm[i,k] times the reconstruction mass of column k, row-normalised | each entity's split over communities, read with each community's weight | Penalty_A/B, domain balance, concentration floor, **the temporal prior and the T1↔T2 matching** |
| The article, for comparison | data term on X (data space); prior on p(i\|k) and p(k) (parameter space); memberships reported as p(k\|i) | — |

**How the term works.**
- **Freeze.** At the warm-up epoch (the same as the concentration floor's, 300), the fit's
  current memberships of persisting entities are matched to the T1 memberships:
  - a rectangular Hungarian assignment on the community columns;
  - each pair kept only if it beats the 95th percentile of 200 row-shuffles of the T2 rows.
  The mapping is then frozen and recorded.
- **Penalty.** From then on: weight × the mean over persisting entities of
  KL(T1 membership ‖ T2 membership), mapped onto the matched T2 communities.
  - Each entity is weighted by the share of its T1 membership that lies on matched communities.
    A member of a T1 community with no match is not pushed anywhere.
  - Column norms and column weights are detached, so **the gradient reaches only the persisting
    entity's own row**.
  - Without detaching the column norms, a new member joining an old community would shrink the
    persisting members' unit-norm entries, and the gradient would push new members away.
  - Same detaching logic as ticket 102. The same coupling may affect the concentration floor;
    to be checked.
- **Stopping.** v9.4's two-part stopping test is kept.
- **Regression requirement.** Weight 0, or no prior, must reproduce v9.4 exactly.

**Expected behaviour — to be verified, not yet shown.**

| Change between slices | Expected effect of the prior | Risk | Test |
|---|---|---|---|
| New entities join an old community | none (no prior on them, no gradient reaches them) | none by design | gradient check; planted "growth" |
| A persisting entity moves to another community, old or new | costs weight × KL: the intended inertia; the move happens when the data gain is larger | too large a weight freezes real moves | planted "migration"; calibration |
| An old community splits | persisting members resist being divided | **artificial emergence**: at high weight the change may show only through new entities, giving a spurious "new" community | planted "split" |
| Fewer communities (merge, dissolution) | K is chosen outside the fit; unmatched T1 communities exert no pull | the prior's cost may differ by K and bias the choice of K | planted "merge"; K chosen with and without the prior |
| Matching fails for lack of evidence | unmatched communities carry no prior | "unmatched" is not "emerged" (few persisting entities on the toy) | communities labelled persisted / emerged / unresolved / dissolved from the evidence |

**Bounds of the toy corpus.**
- Live in both slices: authors 4 of 212/253, affiliations 5, journals 3, parent hyperedges 0,
  child hyperedges 24, cousin hyperedges 34, core atoms 123, fringe atoms 118.
- Articles are disjoint (25 vs 36), and only 2 of the 36 T2 articles share an author with T1.
- On the toy the temporal link is therefore almost entirely through words. It can test the
  mechanics and the safeguards, not social continuity.

**Planned tests**, in order, with plan and evidence to follow in FINDINGS:
- T0: regression against v9.4.
- T1: unit checks: gradient check; gauge invariance; permutation; empty persisting set; finite
  loss with unmatched columns; zero gradient on new entities.
- T2: matching against the shuffle null and across seeds.
- T3: planted two-slice scenarios: growth, migration, split, merge, dissolution plus
  emergence.
- T4: interaction with the concentration floor.
- T5: calibration grid on T2, including held-out ties and the text check.
- T6: production runs with and without the prior, and the comparison.

**[UPDATE 2026-10-07 — implementation, first test results, revised calibration plan]**

*Built (`chunk13v10.py`, scripts in `chunk13_execution/temporal_calibration/`).* The prior,
the matching and the loss term are module-level functions (`temporal_match_columns`,
`temporal_mapped_prior`, `temporal_loss_value`) so they can be unit-tested. The stop-gradient
on column norms and weights is as designed. Two changes from the design above, both found by
the tests:
- **The match's chance test.** Comparing the Hungarian-selected pairs with a same-pair null
  accepted 20% of pairs between unrelated memberships (T1h). Now each pair is standardised
  against its own shuffle distribution, the assignment is solved on that standardised excess,
  and a pair is accepted only if it beats the 95th percentile of the *matched* standardised
  values from the shuffles. The selection is then part of the null. Unrelated memberships
  are now accepted 3.8% of the time, and planted permutations are recovered 100%.
- **Prior variants**, owner decision 2026-10-07, implemented as test arms only, not as the
  production default (`temporal_prior_from_seeds`). They use the T1 knee model plus its
  stability-seed refits; the seeds' tensors are not archived, so they are refitted, which
  takes minutes:
  - **consensus prior:** the mean aligned profile across the models;
  - **confidence weighting:** each persisting entity's pull is multiplied by the
    reproducibility of its T1 profile, 1 − its mean JS distance across models / √ln 2.

  Neither is bias-free:
  - **Consensus** pulls entities whose T1 seeds disagree towards a *mixed* profile, and the
    KL direction then penalises a concentrated T2 profile. This could suppress real leader
    formation for exactly the entities whose T1 state is unknown. It also relies on seed
    alignment, which blurs communities that are not present in every seed.
  - **Confidence** measures optimisation stability only, not data uncertainty and not
    correctness. Seeds that agree on a systematically wrong profile get the strongest pull.
    It also tracks how well connected an entity is, so the prior's memory covers mainly the
    connected core, not the periphery.

  It changes the effective weight per entity, so arms are compared at their own best weight.
  Combining the two cancels consensus's main bias, because unstable entities get a mixed
  prior but almost no weight. The diagnosis compares each arm with the true-membership prior
  (below).

*Test results.*
- **T0:** v10 without a prior, or with a prior at weight 0, reproduces v9.4 bit for bit on T1
  and T2. This was tested on C1/K3, C2/K4 and C6/K4, and gives the §6 reference on incline32.
- **T1** (gradient, gauge, permutation, empty set, unmatched columns, zero gradient on new
  rows) and **T1b** (prior variants) pass. T1g confirms that the v9.4 concentration term
  (ticket 102) has the column-norm coupling this design removes: a gradient of 0.015 on
  rows outside its entity set. This is recorded, not fixed.
- **T2, real toy T2, 6 configs × K 2–5 × 10 seeds:** 15.1% of possible pairs are accepted,
  and 38% of fits accept at least one. Accepted pairs are rarely the same across seeds:
  1 T1 community has a consistent target. Persisting entities are mostly words, which are not
  reproducible even within T1 (FINDINGS §32).
- **T2 with atoms excluded** from the persisting set (owner's full-scale plan drops atom
  facets; 70 persisting entities):
  - overall: 11.9% of pairs, 35% of fits, but 5 consistent targets;
  - C2 (28.5%) and C5 (20.0%) improve;
  - C3 and C6 drop to chance.
- **T3, hard-partition planted worlds:** at every weight from 0.03 to 3 the prior missed most
  pass criteria:
  - persisting entities recovered worse;
  - migrants held back;
  - splits hidden, with spurious all-new communities in the toy-like regime;
  - 33–83% of accepted matches wrong in that regime.

  Only new entities were recovered better. These results are superseded as a basis for
  calibration (see below) and kept as the record of what prompted the redesign.
- **Path sensitivity** (T1b, measured 2026-10-07): two priors differing by about 1e-8 gave
  fits that first differ at epoch 313 by one float32 rounding step. Early stopping then fired
  at 938 vs 1,996 epochs, and math_loss ended 0.014 apart. The fits are deterministic run to
  run. Any change to the loss moves the optimisation path, so single-seed comparisons of a
  weight's effect are not reliable. Part of the T3 "effects" may be this.

*Revised calibration plan* (owner decisions 2026-10-07):
- **Calibrate on planted data** (option b), one config (C2), with and without atom
  relations, in parallel on incline. A short check on real T2 follows at the chosen weight.
- **Planted truth is soft.** Profiles are drawn with a tunable mixedness and ties are
  generated from the mixtures, because under a soft partition "migration" is a profile shift,
  not a reassignment.
- **Calibration measures are profile-based:**
  - persisting entities split by how much their true profile changed: distance from the
    fitted T2 profile to the truth for truly stable entities (gain) and for truly changed
    ones (cost);
  - the slope of fitted change against true change (below 1 means change is suppressed);
  - new entities' error;
  - community events detected or missed;
  - reconstruction, convergence, and whether matches are correct.

  No leader classification is used, so 1–3 seeds per world suffice.
- **Diagnosis first.** Arms:
  - no prior;
  - knee prior;
  - consensus;
  - knee + confidence;
  - consensus + confidence;
  - a **true-membership prior (oracle benchmark)**: the prior built from the planted true T1
    profiles, which separates a poor prior from a flawed mechanism;
  - a near-zero-weight control at 1e-6, which separates the prior's pull from path
    sensitivity;
  - a later freeze epoch.
- **Weight grid:** below 0.03, starting at 1e-4.
- **Not implemented, documented as an option for interpreting real data:** entity-level
  *leader classes*:
  - clear leader: top loading ≥ 0.5 and ≥ 0.2 above the second;
  - mixed: top two within 0.1;
  - or, for fitted profiles, a seed-based significance test of top versus second loading
    (≥ 10 seeds; a tie bootstrap for data uncertainty).

  Leader-class changes: switch, leader emergence, leader dissolution, drift. A leader change
  of a near-tied entity speaks about the entity, not about the model's stability. A large
  share of such entities is a question for the data (is it the truth?) and for the model (is
  it stable?).

**[CORRECTION 2026-10-29 — the stop-gradient claim above]** Detaching the column norms keeps the prior's gradient off the
raw cells of non-persisting entities, but not off their normalised values: the persisting entities' update changes the
column norms, and every entity's normalised value in that column changes by a common factor, by the same amount as under
the full gradient (checked on a small example; design doc ticket 107, addendum 2026-10-27 (2)). T1(f) tested raw cells
only. The temporal prior is no longer on the trial path (option 2, update 2026-10-17); recorded so the claim is not
reused.

**[UPDATE 2026-10-13 — facets change under ticket 107]** The new matrix builder (chunk12v3, ticket 107) drops
words and merges child and cousin hyperedges, so the persisting entities this prior acts on change: atoms go,
the merged child layer gets one ID per word set, parents carry no continuity (none in both toy slices), and in
the approach without an author facet only journals and affiliations persist on the social side. An author-based
prior for T2 articles was raised but not adopted (it would hold back topic switching by returning authors).
Details and the other temporal observations: `plans/ticket107-m1-chunk12v3-design.md` §3.

**[UPDATE 2026-10-15]** The KL distance in the prior is to be compared with bounded alternatives (Jensen-Shannon, Hellinger) in the planted two-slice worlds, with an added specialisation scenario: KL resists an entity specialising in its old main community more than a swap, and is unbounded. `plans/ticket107-m1-chunk12v3-design.md` §7.1. **[UPDATE 2026-10-16]** The T1↔T2 matching becomes one-to-many and graded (a transition-matrix of link weights with a chance floor), replacing one-to-one Hungarian pairs, plus descriptive labels (continues / descends from / merges / new / dissolved): design doc §7.2. The temporal architecture itself (incremental prior vs independent fits with event tracking vs one joint model) is reopened pending a persistence measurement. **[UPDATE 2026-10-16]** Measured (CORPUS_STATISTICS.md §9.11: ~90% of entities new in each slice; distinctive continuity 12-28%). Options compared in the design doc §7.3; the owner prefers independent per-slice fits with step-by-step tracking (option 2), which would leave the temporal prior unused; mechanisms affected listed there. **[UPDATE 2026-10-17]** Owner: the trial tests option 2 (independent per-slice fits + tracking) and option 2 with the previous slice's ties included at weight γ < 1; the MetaFac-style prior is not part of either (design doc §7.4).

## 5. Namespace Gotcha

**Relation keys and facet names are different namespaces.** This has caused two separate bugs.

- Relation keys: `'S_Art_Auth'`, `'M_Child_Art'`, `'M_Cousin_Parent'` — keys of `raw_data` and `RELATION_MAP`
- Facet names: `'art'`, `'auth'`, `'core_child_he'`, `'parent_he'` — keys of `dimensions`, `U_final`, `U_prob`

`RELATION_MAP` is the **only** bridge between them. Never compare one against the other
directly; route through `get_required_facets()`.

---

## 6. Environment

```
Conda env : tensor_env
Path      : /mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env
Python    : 3.10
torch     : 2.11.0+cu130    (CUDA unavailable on login/incline nodes; available on compute)
optuna    : 4.9.0
numpy     : 2.2.5
scipy     : 1.15.3
```

**Optuna 4.9 note:** `optuna._hypervolume.WFG` **no longer exists**. Use
`from optuna._hypervolume import compute_hypervolume` and call
`compute_hypervolume(pts, ref_point)`. Verified correct against a hand-computed 2D case, and
against `inspect.signature` on the installed package (§4.14).

`EXPECTED_OPTUNA_VERSION` (Module 4 §S2/3) is still hardcoded to `"4.1.0"`, so every run
prints a spurious HPC WARNING about a version mismatch against the real `4.9.0` environment.
Cosmetic only — left open, see ticket 71.

**JSON / numpy-scalar note (ticket 68):** `evaluate_dimensional_collapse`,
`evaluate_topological_coherence`, and `evaluate_socio_semantic_reality` now explicitly cast
their return values to native Python `float` at their own `return` statements — numpy
scalars (float32/float64) are not JSON-serializable via stdlib `json`, which is what
Optuna's `trial.set_user_attr(...)` uses under the hood (`TypeError: Object of type float32
is not JSON serializable`). `float(np.nan)` is safe here: `np.nan` is already a native
Python `float`, and stdlib `json.dumps` accepts it by default, emitting the bare literal
`NaN` — which `json.loads` reads back fine, but **is not valid strict JSON** (RFC 8259
disallows `NaN`/`Infinity`). This has not broken anything in this codebase because nothing
here re-parses these JSON blobs with a strict parser, but treat it as a latent trap if any
of the `.json` manifests this pipeline writes (`model_metadata.json`,
`scout_methodology_report.json`, `master_dual_track_stability_report.json`) are ever
consumed by non-Python tooling — a strict JSON parser (many are, outside Python) will reject
a bare `NaN` token.

**Data path:**
`/mnt/hum01-home01/p91688di/tensor_data_staging/toy_large/outputs/Star_extended_matrices_t1.pkl`
(T2 slice: `Star_extended_matrices_t2.pkl`, same directory — not yet wired into the pipeline,
see §10.)

**[UPDATED 2026-10-02, v9.4, tickets 100/102-104]** Results in `results/v9.4.t1_v2/` (fresh study names). The objective's semantic and domain-balance penalties read reconstruction-weighted membership (ticket 100); the inner loss includes the concentration floor (ticket 102: `LAMBDA_CONC = 0.1`, `CONC_GAMMA = 0.8`, `CONC_WARMUP = 300`; set `LAMBDA_CONC = 0.0` to switch it off) with the two-part stopping test. Same launcher, same steps (`sbatch submit_chunk13v9.sh`, then `merge_chunk13_reports.py` and `select_models.py`, both now defaulting to v9.4). `check_cross_machine.sh` reference is now 0.8629798889160156 / 770 epochs. About 17% more time per epoch, epoch counts similar. Not bit-comparable to v9.2/v9.3 models. Scripts that load the module must import torch before numpy to reproduce fits (ticket 104).

**[UPDATED 2026-10-01, v9.3, tickets 92-101]** `K_LIST = [2,3,4,5]`, results in `results/v9.3.t1_v2/`. Launcher adds `python -u`, `ATEN_CPU_CAPABILITY=default`, `MKL_CBWR=COMPATIBLE`. After all tasks: `python merge_chunk13_reports.py` then `python select_models.py` (writes `model_selection.json`/`.md`). Run `sbatch check_cross_machine.sh` once to verify ticket 101. Expected cost per config similar to the 2026-09-30 run: K=6 is gone; duplicates now cost nothing; extensions and stability seeds that need it run up to 8,000 epochs (observed ≤2,876).

**[UPDATED 2026-09-30, ticket 90]** Production default data is now `Star_extended_matrices_t1_v2.pkl` (chunk12v2), overridable with `--data`. `submit_chunk13v9.sh` is now a 6-task array (`--array=0-5`, one config per task via `--config`, `multicore`, 2 cores, 16 GB, 24 h; logs `logs/chunk13v9_<array>_<task>.out`); after all tasks finish run `python merge_chunk13_reports.py` in the execution directory. The single-job script shown below is the pre-2026-09-30 version, kept for the record. Rough per-config cost: about 1,250 fits (500 scout, 200 deep dive, up to 50 archive re-runs, up to 500 stability fits) at 5-8 s each, so 2-3 h, more if K=6 needs the non-convergence top-up.

**SLURM submission pattern** — `submit_chunk13v9.sh` now exists on disk (adapted from v8's;
none had been created for v9 before ticket 76). **Single-threaded, matching `set_seeds()`'s
`torch.set_num_threads(1)`** (ticket 76, §4.16) — do not restore `=4` here without also
reverting the code:

```bash
#!/bin/bash --login
#SBATCH --job-name=chunk13_v9
#SBATCH --partition=multicore
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=08:00:00

source /mnt/hum01-home01/p91688di/miniconda3/etc/profile.d/conda.sh
conda activate tensor_env
export LD_LIBRARY_PATH=/mnt/hum01-home01/p91688di/miniconda3/envs/tensor_env/lib:$LD_LIBRARY_PATH
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1

python chunk13v9.py
```

**Compute estimate (ticket 76):** C1-C6 × K=[2,3,4] × `SCOUT_TRIALS=DEEP_DIVE_TRIALS=100`
(the constants actually in code today — not the 20 used in an earlier planning estimate),
single-threaded: ≈**4.2 hours** baseline (3000 total trials × ~5.03s/trial, timed directly on
C6), **4.7-5 hours** with a buffer for ticket-75 non-convergence top-up. See ticket 76 in §8
for the full derivation.

---

## 7. Conventions

- **Single `.py` file.** No `import` statements between modules — Module 1's definitions are
  in scope for everything textually below them.
- **Module 1 owns all constants and topology.** If a constant or topology definition appears
  twice, delete the later copy.
- **Deviations from the original plan are acceptable** when they are genuine improvements
  (squared penalties, continuous message passing, Pareto multi-objective). Note them in a
  comment so future readers know they were deliberate.
- Imports belong at the **top** of the file, not scattered at section boundaries. (Still
  violated in several places — tickets 23/36, left as non-critical.)

---

## 8. Open Defect Register

### Parse-blocking (discovered this session — the file could not import at all)

| # | Location | Issue | Status |
|---|---|---|---|
| 70 | M1 §1.7, `load_and_validate_data` | `if missing:` body not indented under the `if` — `SyntaxError`, blocked the entire file from parsing | **Closed.** Indented. |
| — | M2 §2.2, `run_inner_solver` | `else:` misaligned with its `if key in raw_data:` (was at 12 spaces, needed 8), body under it also misaligned | **Closed** (was already flagged as "Pending" at the bottom of this section; fixed alongside 70/49). |
| 49 | M4 §S4, `extract_and_archive_pareto_front` | `diagnostics.update(evaluation)` and the reproducibility-check block sat outside the `try:` scope (dedented to column 0) but referenced names defined inside it — `SyntaxError` | **Closed.** Re-indented inside `try:`. |

### Critical — runtime failure

| # | Location | Issue | Status |
|---|---|---|---|
| 52 | M4 §S5 | `diagnostics.get("soc_penalty", 0.0)` — key never existed; `Z_final` discarded as `_`. See §4.13. | **Closed.** `Z_final` captured; calls `evaluate_complete_solution()` per seed via ticket 69's consolidation. |
| 58 | M4 §S2/S4/S5 | Three separate `if __name__ == "__main__":` blocks; §S4/§S5 pointed at the placeholder path `"./data/lean_matrices.pkl"` | **Closed.** Consolidated into one block at end of file (line 2084), real data path, all three phases chained. |
| 67 | M3 §5.2, `objective()` | Never passed `K` to `run_inner_solver` — only buried `'K': K_fixed` inside the `params` dict, which the function doesn't read. `TypeError: missing 1 required positional argument: 'K'` on every trial. Found via the post-Batch-C smoke test, not previously registered. | **Closed.** `K=K_fixed` passed explicitly. |
| 68 | M3 §2/§3/§4 evaluator returns | `evaluate_dimensional_collapse`, `evaluate_topological_coherence`, `evaluate_socio_semantic_reality` returned numpy scalars; `trial.set_user_attr(...)` → stdlib `json.dumps` → `TypeError: Object of type float32 is not JSON serializable` on every trial. Found via smoke test. | **Closed.** Cast to native `float` at each function's own `return`, not just in the aggregator — see §6 JSON note. |
| 69 | M3 §5.2, `objective()` | Reimplemented §5.1's evaluation sequence inline instead of calling `evaluate_complete_solution()`, on raw (non-numpy) tensors. Root cause of ticket 68 being reachable and of the original 5-value-unpack regression (see ticket 31/32 history). | **Closed.** `objective()` now calls `evaluate_complete_solution()` directly (§4.13, §3). |
| 83 | M2, `run_inner_solver` | `lambda_l1 = params['lambda_l1']` (line 522) is a hard `[]` lookup. Ticket 78 fixed `lambda_l1` at `0.0` and removed it from `trial.suggest_float` — it is recorded only via `trial.set_user_attr`, which does **not** enter `trial.params`. The Optuna objective itself never hits this (it builds its own `hyperparams` dict with `'lambda_l1'` explicit, §5.2), but §S4's archiver (`params=trial.params`) and §S5's stability loop (`params=metadata["hyperparameters"]`, itself a serialization of `trial.params`) both pass it straight through — both raise `KeyError` on every call. A production run would complete the full ~4-5h Optuna search (§6, ticket 76) and only crash at the archiving stage. Found while mapping the file for the ticket 82 domain-balance design work, unrelated to it. | **Closed.** `params.get('lambda_l1', 0.0)`, matching the existing `lambda_z_offdiag` readout on the next line. Verified directly: reproduced the exact `params` shape `trial.params` has post-ticket-78 (`{'lambda_z_offdiag': ...}`, no `'lambda_l1'` key) and confirmed `run_inner_solver` no longer raises. |

### Silent incorrect computation

| # | Location | Issue | Status |
|---|---|---|---|
| 25 | M3 §S4 | Dead-community guard appended `1.0` for all four target facets, including facets absent from `U_prob` — systematically inflated `Penalty_A` for configs with fewer active facets | **Closed.** Only appends for facets actually in `U_prob`. |
| 54 | M4 §S5 | Described: `break` on first seed failure leaves statistics computed over a partial sample with no warning; `np.std([x], ddof=1)` returns `NaN` when only one seed succeeded | **STALE — verified, left as-is.** Current code aborts and `continue`s to the next trial on any failed seed (does not fall through to partial-sample stats), and guards `ddof=1` with `len(...) > 1 else 0.0`. Description no longer matches the code. |
| 57 | M1 / M4 §1 | Described: `PIPELINE_VERSION` defined twice with different values | **STALE — verified, left as-is.** Only one assignment exists (`"v9.1.time_slice_1"`); `"v4.2_pareto"` is a comment string in Module 4's header, not a second assignment. |
| 60 | M3 §2/§4, M1 §1.8 | **New.** Entity index maps are GLOBAL across chunk12 time slices; only `art` is slice-specific (§11). A slice's matrices are padded with structurally-zero rows/cols for entities belonging to the other slice — at least 53–61% of authors/parent-hyperedges/etc. in T1 (§11). Collapse mass and monopoly/baseline calculations averaged over ALL rows including dead ones. | **Closed.** `build_presence_masks()` added (M1 §1.8); threaded into `evaluate_dimensional_collapse` (live-count normalization) and `evaluate_socio_semantic_reality` Parts A/B (baseline + monopoly scan restricted to live rows). **[SUPERSEDED — 2026-09-23]** the `evaluate_dimensional_collapse` half is no longer accurate: that function was rewritten on `Z_scaled` (tickets 79/80, FINDINGS §17) and its own docstring now says directly "No presence_masks / live-entity normalisation needed here... every relation's input is already Frobenius-normalised" — matching this file's own historical note near §4.4 ("kept in place; superseded as 'the fix' by the larger finding"), which this register row was never updated to reflect. The `evaluate_socio_semantic_reality` Parts A/B half is unaffected and still current (verified, chunk13v9.py L1256-1289). |
| 61 | M2, `run_inner_solver` trace loss | **New.** `relation_recon` hardcoded `||X||² = 1.0` (valid only because X is Frobenius-normalized to unit norm) — wrong for an empty relation (true `||X||² = 0`), giving a permanent unremovable loss floor. Dormant today (no T1/T2 relation is empty) but live for the full corpus. | **Closed.** `target_norm_sq` is `0.0` for relations with `fro_norm <= 0`, `1.0` otherwise; one-time warning per empty relation. |
| 64 | M2, `initialize_tucker_adapted_nndsvd_and_propagate` | **New — MULTI-ANCHOR OVERWRITE, most important fix this session.** Every anchor shares the same column facet (`'art'`); the per-anchor SVD loop assigned `U_np['art']` independently per anchor, so the second anchor silently overwrote the first's article embedding (affects C2, C5, C6 — all dual-anchor). | **Closed.** Restored the v7 approach: all active anchors vstacked into one joint SVD (valid since they share the column space), left singular vectors sliced back per anchor by row offset, shared right singular vectors assigned to `'art'` once. Smoke-tested on C6 specifically (dual-anchor) — passed. |

### Conditional — environment or ordering dependent

| # | Location | Issue | Status |
|---|---|---|---|
| 22 | M3 §S3 | Returns `(0.0, np.nan)` when no anchors active — confirm `np.nan` cannot propagate into the Optuna objective value | **Resolved, no fix needed.** Verified: `coherence_pen` (`0.0`, not the nan) is what feeds `sociological_penalty`; the nan (`weakest_mean`) is only ever stored as a `trial.set_user_attr(...)` for logging. Confirmed safe against the installed json/Optuna stack (§6). |
| 26 | M3 §S4 | `scipy.sparse.dot()` may return `np.matrix` on some versions — `sum(child_paths)` and `len()` behave incorrectly on matrices | **Open, unchanged.** Not independently reproducible without a scipy version where this regresses; left as environment-conditional per original register. |
| 50 | M4 §S4 | `dimensions` may be `None`; S2 has a guard, S4 does not | **Closed.** `if dimensions is None: raise KeyError(...)` added to S4, matching S2. |
| 53 | M4 §S4 + §S5 | `NumpyEncoder` redefined in S5 without the `torch.Tensor` case S4 added — later definition wins, breaking tensor serialisation | **Closed.** Deduped; kept the S4 definition (includes the `torch.Tensor` case). |
| 41 | M4 §S1 | `OPTUNA_JOURNAL_PATH` parent directory never created | **Open, unchanged, confirmed inert.** Grepped: `OPTUNA_JOURNAL_PATH` is never referenced anywhere else in the file — dead config, so the missing-directory issue can't currently bite. Worth deleting or wiring in, not urgent. |
| 85 | M2, `initialize_tucker_adapted_nndsvd_and_propagate` (lines ~351, ~524) | **New — found this session while bit-exact-verifying ticket 82's E2 addition, unrelated to it.** Iterates `active_facets` — a raw Python `set()` — directly, which §4.9 already names as exactly this hazard for a different function ("Never iterate a raw `set()`... unordered iteration produces non-deterministic tensor geometry"). Confirmed, not just suspected: `fit_production('C6', 4, ...)` at the same seed gave *different* `math_loss` across separate process launches (bit-identical *within* one process — ticket 76's single-threading fix is intact and unaffected) — fixing `PYTHONHASHSEED` across launches made results bit-identical again, confirming Python's hash-randomized `set()` iteration order as the exact cause, not a new source of within-run non-determinism. | **Closed 2026-09-30.** `sorted(active_facets)` at all three sites: the random draw in init step 1 (which also fixes the key order of the step-3.5 noise draw), the `U_raw` dict and the `U_final` dict. Test (FINDINGS §26): all six configs at K=4, full 2000-epoch fits, launched as separate processes with `PYTHONHASHSEED` 1/2/3/random — before the fix every config gave a different fit per launch (C3 `math_loss` 0.826-0.847, and one launch hit the 2000-epoch ceiling unconverged); after it, all four launches byte-identical in every config. End-to-end check (whole Module 4 chain for C6, two launches, different hash seeds): both reports identical and all 10 archived tensor files byte-identical. The ticket 64 C6 multi-anchor path ran cleanly in the same tests. *(Original status, kept: "Open, not fixed. Out of scope for ticket 82; flagged rather than silently worked around.")* |

### Non-critical — deviation or maintenance risk

| # | Location | Issue | Status |
|---|---|---|---|
| 23 | M3 | `import` statements at the bottom of sections rather than file top | **Open — deliberate, do not touch.** |
| 27 | M3 §S4 | Part B applies `max_monopoly` to all semantic nodes, not just 95th-percentile elites — undocumented methodological change from plan | **Open — deliberate, do not touch.** |
| 35 | M3 §S5 | Lambda weights removed from penalty aggregation — undocumented | **Open — deliberate, do not touch (§4.12).** |
| 36 | M3 §S5 | `optuna` not imported at top of Module 3 | **Open — deliberate, do not touch.** |
| 43 | M4 §S1 | `torch.use_deterministic_algorithms(True, warn_only=True)` — determinism not guaranteed on GPU | **Closed.** Tested `torch.use_deterministic_algorithms(True)` (no `warn_only`) against a real C6/K=4/50-epoch fit — completed with no exception. `warn_only` removed from `set_seeds()`. **Caveat:** this environment has no CUDA (login/incline node, `DEVICE=cpu` always) — only the CPU path is verified; GPU determinism on a compute node with actual CUDA ops is still unconfirmed. See §4.16. |
| 46 | M4 §S3 | `len(study.trials)` counts pruned and failed trials — Deep Dive phase may under-run | **Closed, subsumed by ticket 75.** Both Scout and Deep Dive now loop on a COMPLETED-AND-CONVERGED count (`t.state == TrialState.COMPLETE and t.user_attrs.get("converged", False)`) rather than raw `len(study.trials)`, with a `target*3` safety-valve attempt cap that prints a warning instead of looping forever. |
| 48 | M4 §S4 | `evaluate_complete_solution` called twice identically — redundant compute | **Closed.** Duplicate call removed. |
| 66 | M3 §S4 target_facets | Whether to add `parent_he` to `target_facets` | **Flagged, not decided. Do not touch.** |
| 71 | M4 §S2/3 | `EXPECTED_OPTUNA_VERSION` hardcoded to `"4.1.0"`, prints a spurious mismatch warning every run against the real `4.9.0` environment | **Open, cosmetic only.** New this session; not fixed. |
| 72 | M1 §1.2, `INNER_EPOCHS`/`LEARNING_RATE` | Module-level constants were **dead** — never referenced anywhere else in the file; every `run_inner_solver` call site relied on the function's own hardcoded defaults, which happened to numerically match the constants but weren't driven by them. | **Closed.** `run_inner_solver`'s defaults are now `inner_epochs=INNER_EPOCHS, learning_rate=LEARNING_RATE` — one place to change the setting, all three call sites (Optuna objective, §S4 archiver, §S5 stability) inherit it. `INNER_EPOCHS` also raised 400→2000 as a **ceiling** (not a target — the relative early-stopping check decides actual per-run length) as part of ticket 74's fix — see §4.8 and ticket 74. |
| 73 | M2, `run_inner_solver`, §B Sociological Reality | `sparsity_loss = torch.sum(u_mat)` over `U_norm`'s unit-L2 columns was structurally ~150–172 regardless of what the model learned (≈√N per column × 9 facets × K=4) — v8 normalized this (`l1_penalty / (global_dims[f] * K)`); v9 had dropped it. | **Closed and verified.** Now a mean over all `U_norm` entries (`sparsity_loss / num_sparsity_entries`). **Recomputed post-ticket-74 (real, converged fit — C6, K=4, current code): `mean_sparsity = 0.0134`** (`total_sum=149.59`, `num_entries=11164`, epoch 955, `math_loss=0.7747`). Landed close to the old stale 0.0153 figure despite the earlier model not actually fitting — coincidence, not validation of the earlier number; treat both as independent measurements. Per-facet mean ranges 0.0085 (`core_atom`) to 0.079 (`art`) — full table in `diagnostic_results/fix3_sparsity_measure.json`. **Implied `lambda_l1` range for `lambda_l1 * mean_sparsity` to land in `[0.01, 1.0]` (a plausible order-of-magnitude window against `recon_loss` O(0.7-10)): `[0.75, 74.6]`.** Current `suggest_float('lambda_l1', 1e-4, 1.0, log=True)` sits entirely below this window — its upper bound (1.0) is roughly the *lower* bound of the useful range, confirming the original diagnosis that the whole search range is inert. **Range left unchanged in code** — bounds are the user's call, not set this session. |
| 74 | M2, `run_inner_solver` — softplus reparameterisation | **Root cause found and fixed.** Split from ticket 73. Even with L1 fully removed or correctly normalized, `recon_loss` on C6/K=4/lr=0.01/400 epochs plateaued at ~0.956-0.961 and the `auth` facet's median `U_prob` row-max loading never moved off the uniform-over-K baseline (0.25) across 400 epochs of training. Root cause: **softplus's gradient (`sigmoid(raw)`) vanishes for the small positive values this pipeline's init produces** (70-90% of most facets' entries start at `raw ≈ -9.2`, `sigmoid ≈ 1e-4`), starving the bulk of `U` of any meaningful gradient regardless of learning rate. Confirmed via a controlled test (softplus vs v7/v8-style `tensor.clamp_(min=1e-7)` positivity, every other component held identical): clamping broke through the plateau (recon_loss 0.80 and still descending vs 0.96 plateaued) and the median row-max moved during training (0.25→0.54 vs 0.25→0.26 frozen). Two other suspects were tested and ruled out along the way: the (separately real) unnormalized-L1 term (ticket 73) accounted for only ~4% of the gap; the missing NNDSVDar stabilization noise (restored, see §4.15/init function) broke initial symmetry but did not restore training-time differentiation on its own. Full writeup and numbers: §4.8 (rewritten, not just flipped, so this reasoning doesn't get silently reintroduced). **Fixed:** softplus removed from `initialize_tucker_adapted_nndsvd_and_propagate` and `run_inner_solver`; parameters held directly positive with `clamp_(min=1e-7)` after every `optimizer.step()`, matching v7/v8. | **Closed.** |
| 75 | M3 §5.2 `objective()`; M4 §S2/S3, §S4 | **New — the standing "converged flag unread" item, now fixed.** `objective()` never read `diagnostics["converged"]`; a trial hitting the 2000-epoch ceiling returned a plausible `recon_loss` and entered the Pareto front indistinguishably from a converged trial. Demonstrated in the diagnostic investigation (Run 11 at K=6, plus other runs during the same investigation). **[Citation trimmed 2026-09-23:** the row previously also named "Run 8 at K=6" and "Part M's K=6 sweep" as supporting runs; neither resolves against `FINDINGS.md`, `diagnostic_scripts/`, or `diagnostic_results/`, and the user could not recall what they referred to, so they were dropped rather than left as unverifiable citations. The fix itself is unaffected — its mechanism (the `user_attrs`, all three downstream filters) was independently re-verified directly against the live code, separate from this citation question. Original wording is in git history (commit `8e3f790` and earlier).]** | **Closed.** Design: **flag, don't prune** — a pruned trial teaches `NSGAIISampler` nothing, so it would keep resampling the region that caused non-convergence instead of steering away; flagging also keeps the data queryable (does non-convergence correlate with `lambda_z_offdiag`, `K`, or config?) and is reversible. `objective()` now sets `trial.set_user_attr("converged", ...)` and `"epochs_run"` right after `run_inner_solver` returns, and prints a visible `[!] Trial N did not converge` line; the actual `(pure_recon_loss, sociological_penalty)` values are still returned unmodified — no artificial penalty substituted. Filtered at all three downstream consumers: (i) M4 §S2/S3's `valid_pts`/hypervolume calc now uses `converged_trials = [t for t in study.best_trials if t.user_attrs.get("converged", False)]`, with a warning printed if filtering empties the front; (ii) M4 §S4's `pareto_trials` (the archiver — most consequential of the three, since archived models get stability-tested) filters identically before sorting/sampling; (iii) M4 §S5's stability loop was verified consistent, not touched — it already raises `RuntimeError("Silent optimizer failure...")` per seed on `not diagnostics.get("converged", True)`, which the flag doesn't contradict. Trial budget top-up (also closes ticket 46): Scout and Deep Dive both replaced their fixed-`n_trials` `study.optimize()` call with a loop that runs one trial at a time until a **completed-and-converged** count reaches the target, capped at `target*3` attempts with a printed warning if the cap is hit. `methodology_report[config_id][K]` gained `"trials_converged"` / `"trials_not_converged"` fields. Smoke-tested (3-trial in-process study, C6/K=4): all `user_attrs` populated correctly, filtering behaves as designed. |
| 76 | M4 §S1 `set_seeds()` | **New.** Non-determinism at a fixed `MASTER_SEED` traced (prior diagnostic round) to multi-threaded BLAS/OMP reduction non-associativity — confirmed fixed by `torch.set_num_threads(1)` (bit-identical repeats, zero max diff across the full loss history). Not yet wired into the source. | **Closed.** `torch.set_num_threads(1)` added as the first line of `set_seeds()` (not only at module level) so it's reasserted on every call — every real entry point (`objective()`, §S4 archiver, §S5 stability loop) calls `set_seeds()` first thing, guaranteeing the setting is active before any tensor op in each of them. `submit_chunk13v9.sh` created (adapted from v8's, none existed for v9 before) with `OMP_NUM_THREADS=1` / `OPENBLAS_NUM_THREADS=1` / `MKL_NUM_THREADS=1` / `VECLIB_MAXIMUM_THREADS=1` / `NUMEXPR_NUM_THREADS=1`, matching the code. §6's embedded SLURM snippet updated to match. **Compute re-estimate, single-threaded, post-fix:** timed C6/K=2,3,4 directly (worst-case topology, dual-anchor) — 4.57s/5.27s/5.27s per full trial (solver+eval) at 867/994/988 epochs to convergence. For C1–C6 × K=[2,3,4] at the code's actual `SCOUT_TRIALS=DEEP_DIVE_TRIALS=100` (not 20 — flagging this: 20 was an earlier planning-stage figure, the constants in code today are 100/100): Scout = 6×3×100 = 1800 trials, Deep Dive top-up = 6 configs × `top_k_to_keep=max(2,int(0.4×3))=2` × 100 additional trials = 1200 trials, 3000 trials total × ~5.03s avg ≈ **4.2 hours**, before FIX 1's non-convergence top-up. With a ~15% buffer for that (Run 8-style high-`lambda_z_offdiag` non-convergence, low-frequency per Part M) ≈ **4.7-5 hours**. Notably not a 3-4x slowdown vs, the earlier multi-threaded estimate — at this problem's matrix sizes, thread-spawn overhead apparently offset most of the parallel benefit anyway; that earlier ~4h figure also predates the ticket-74 epoch-ceiling raise to 2000, so the two aren't a clean before/after regardless. `submit_chunk13v9.sh`'s `--time` set to `08:00:00` for headroom. |
| 78 | M3 §5.2, `create_optuna_objective` — `lambda_l1` | Ticket 77's widened range `[0.75, 74.6]` was tested (Tests 1/3/4/5, diagnostic session) and found to evacuate row mass rather than concentrate it, at real `recon_loss` cost, while the hairball it exists to prevent does not occur at `lambda_l1=0` (FINDINGS §6). | **Closed.** `lambda_l1` fixed at `0.0`, `suggest_float` call removed from `objective()`. `sparsity_loss` itself is still computed in `run_inner_solver` (unchanged) — only its weight in `total_loss` is now always zero. Added `diagnostics["raw_sparsity_loss"]` (unweighted) so it stays observable even though it no longer affects training, and `trial.set_user_attr("lambda_l1_fixed", True)` for visibility in Optuna's own records. Explicitly a **toy-corpus decision**: comment at the call site states it must be re-tested at 22k articles (more entities per community may make smearing more available there), and names the L1/L2 ratio per live entity (not `U_prob` row-max) as the detector to use for that retest. |
| 77 | M3 §5.2, `create_optuna_objective` — `lambda_l1` search range | Range `suggest_float('lambda_l1', 1e-4, 1.0, log=True)` was measured (ticket 73) to be entirely inert: `lambda_l1 * mean_sparsity` never exceeded 0.0134 against `recon_loss` O(0.7-10). | **Superseded by ticket 78** (`lambda_l1` fixed at 0.0, not tuned at all). The range-widening and Test 1 measurement below are kept as the evidentiary record for *why* ticket 78 happened, not as the current state of the code. New range `[0.75, 74.6]`, derived from the measured `mean_sparsity ≈ 0.0134` (C6/K=4/T1, ticket 73's post-normalization figure) so that `lambda_l1 * mean_sparsity ∈ [~0.01, ~1.0]`. Comment at the call site records the derivation and flags that it **must be re-measured before the 22k-article run** — `mean_sparsity` is a mean over unit-L2-norm columns and scales roughly as `1/sqrt(facet size)` (§4.3), so a bound calibrated on this toy corpus's facet sizes will be wrong by an order of magnitude or more at full scale. **Test 1** (sweep `lambda_l1 ∈ {0.0, 0.75, 5.0, 25.0, 74.6}`, `lambda_z_offdiag=0.05`, C6/K=4/T1, all 5 converged, no ceiling hits, single-threaded determinism re-confirmed bit-identical): the new range is **not inert** — `mean_sparsity` falls monotonically (0.0135→0.0098→0.0064→0.0041→0.0034) and `recon_loss` degrades monotonically (0.7746→0.7797→0.8060→0.8968→0.9282), so `lambda_l1` now has a real, monotonic cost. **But it does not do what the naive interpretation of "L1 sparsity" suggests**: mean `U_prob` row-max (per-entity membership concentration) does **not** rise with `lambda_l1` — across most facets it *falls*, sometimes sharply (`fringe_atom` mean row-max: 0.83 at λ=0 → 0.44 at λ=5, staying low through λ=74.6; `affil` 0.69→0.42; `parent_he` 0.85→0.53). Root cause: the L1 penalty operates on `U_norm`'s unit-**column**-norm entries (sparse *columns* = few entities per community), which is a different sparsity notion from row-max (sparse *rows* = one community per entity) — pushing one down does not push the other up, and empirically pushes it down too. `mass_share` across the 4 communities stayed roughly balanced (no collapse) at every tested `lambda_l1`. Full per-facet, per-λ numbers (no aggregation) in `diagnostic_results/test1_lambda_l1_sweep.json`. **Practical implication:** raising `lambda_l1` toward the top of its new range buys *less* per-entity concentration, not more, while still costing `recon_loss` — Optuna may not find much use for the top of this range on the concentration axis specifically (it may still help via the `sociological_penalty`'s other terms, not tested here). |
| 88 | M1 §1.1/§1.2 + M4 §S1 "PHASE 1A" (was lines ~1686, ~1691, ~1695, ~1696) | **New — four constants re-declared at module level in Module 4, duplicating Module 1's.** `DEVICE`, `MASTER_SEED`, `ENTROPY_THRESHOLD` and `TARGET_COHERENCE` each had a second module-level assignment in Module 4's "PHASE 1A: HARDWARE & MLOPS CONSTANTS" block, contradicting §7's "Module 1 owns all constants... delete the later copy". Found by a mechanical `ast` audit, not by a failure — **no observable behavioural difference existed**, and the confusion this looks like was checked for explicitly before touching anything, rather than assumed absent (ticket 57's precedent is that a duplicate-definition report can itself be wrong). Verified directly against the live file, not the audit's prior claim: both copies of each held identical values (`DEVICE`: the byte-identical `torch.device("cuda" if torch.cuda.is_available() else "cpu")` expression, `cpu` on this node with `torch.cuda.is_available()` `False`; `MASTER_SEED` 42/42; `ENTROPY_THRESHOLD` 0.60/0.60; `TARGET_COHERENCE` 0.50/0.50). Every one of the ~20 usage sites resolves to the *second* copy today regardless of where it sits textually — the file is a single top-to-bottom script with no inter-module imports (§2/§7), everything executable is under the one `if __name__ == "__main__":` at the end (ticket 58), and Python resolves a global name inside a function body at call time against the module namespace as it stands then, so a use textually above line 1686 still saw line 1686's value. Checked by AST that the only *module-level* (import-time) reads are `print(... {DEVICE})` (~1687), `def set_seeds(seed=MASTER_SEED)`'s default (~1713, bound at `def`-execution time) and `set_seeds(MASTER_SEED)` (~1742) — all three sit below both assignment sites, so they are unaffected either way. Not two confused entities under one name: one constant re-declared twice, safely consolidatable. | **Closed.** All four later copies deleted; Module 1's declarations are the single source of truth, with a comment left at the deletion site naming the ticket and §7's rule. `MAX_MONOPOLY = 0.85` and `CONFIG_IDS` in the same block were left alone — each is defined exactly once (M1 §1.2's `MAX_MONOPOLY` is commented out, so M4's is not a duplicate). Verified: `py_compile` passes; a re-run of the same AST audit finds each of the four defined exactly once; the module imports cleanly via `diagnostic_blocks.load_module()` with all four reading their Module 1 values (`cpu` / 42 / 0.6 / 0.5). **No production fit was run** — SESSION_PROTOCOL §B forbids assuming `lambda_l1`/`lambda_z_offdiag` when a prompt doesn't state them, and none of the four names is read by the solver's numerics anyway; note the edit changes `chunk13v9.py`'s content hash and therefore invalidates every `fit_or_load()` cache entry (§D), as any edit to this file does. |
| 89 | M4 §S5, `run_dual_track_stability_analysis` — seeding | **New, found 2026-09-30 in the pre-production smoke test.** The seed loop called `set_seeds(seed_val)` and then passed `seed_function=set_seeds` to `run_inner_solver`, which calls `seed_function()` with no argument at its start — resetting every stability run to `MASTER_SEED`. All 10 "stability seeds" therefore reproduced one fit, and Track A/B consensus was 1.0000 ± 0.0000 by construction. No full production run had reached this phase, so no reported result is affected. | **Closed 2026-09-30.** `seed_function=lambda s=seed_val: set_seeds(s)`. Re-run on the smoke-test models (C6, 3 seeds): consensus now 0.68-0.80 with SDs 0.04-0.15, a real measurement. The §S4 archiver's `seed_function=set_seeds` is correct (it must reproduce the trial at `MASTER_SEED`) and was left as is. Known side issue, not fixed: NSGA-II can propose the same `lambda_z_offdiag` twice, and the archiver then keeps both identical models, which duplicates stability compute. |
| 90 | M3 §5.1 aggregation; M4 `__main__`; launcher | **Production settings for the first full toy-corpus run (owner decisions, 2026-09-30).** | **Applied 2026-09-30.** (1) `COHERENCE_PEN_WEIGHT = 0.0` and `DOMAIN_BALANCE_PEN_WEIGHT = 0.0` multiply the two terms inside `sociological_penalty`. Both terms are still computed, returned and logged unweighted (`domain_balance_pen` and `mean_dev_k` are now also Optuna user attrs; both weights are recorded per trial and in the environment metadata), so either can be re-enabled by changing its weight. Reasons: `coherence_pen` never fired and reads a gauge-dependent input (§4.17); `dev_k` carries no signal on this corpus (FINDINGS §25). On the toy grid `coherence_pen` was always 0.0, so zeroing it changes no number there. (2) Input data default is now `Star_extended_matrices_t1_v2.pkl` (chunk12v2, ticket 84 grammar damping), chosen by the owner. The record shows only the mixed Phase-3 mechanism test for this data; the overall v1-vs-v2 quality comparison (ticket 84 follow-up 5) has not been run. (3) `PIPELINE_VERSION = "v9.2.t1_v2"`, so results go to a fresh `results/v9.2.t1_v2/` with new study names. (4) `--config Cn` runs one config; `submit_chunk13v9.sh` is now a 6-task SLURM array (one config per task, 24 h, 2 cores, 16 GB), and each task writes `scout_methodology_report_Cn.json`, `master_dual_track_stability_report_Cn.json` and `run_manifest_Cn.json` (script and data sha256, SLURM ids); `merge_chunk13_reports.py` combines them and checks that all tasks ran the same script, data and weights. Split by config, not by config/K, because the hypervolume filter that picks deep-dive K values needs every K of one config; nothing in Module 4 compares models across configs. See §6. |
| — | (Test 2, informational only — no ticket, no code change; see below) | Whether the pipeline "hoards" ubiquitous semantics without a ubiquity-discounted L1 term. | **Investigated, inconclusive by design (small sample), see write-up below the table.** |

### Open — pending decision, not yet code-changed

These are analytical findings from diagnostic sessions after ticket 78. No source changes
have been made for any of them; each requires a design decision before implementation.
Full evidence for all four is in FINDINGS.md §12–§16.

| # | Location | Issue | Status |
|---|---|---|---|
| 79 | M2, `U_scales` construction | **U_scales is an undetermined free direction in the loss, not a mass measure.** Proven algebraically (scale a `U_pos` column by *c*, compensate in the corresponding `Z_pos` rows/cols, and `recon_loss`/`sparsity_loss`/`z_offdiag_loss`/`U_norm`/`Z_scaled` are all unchanged to float precision while `U_scales` changes by exactly *c*) and confirmed empirically (CV up to 1.2 for the same facet/community across differently-initialised runs with near-identical `recon_loss`). Invalidates the "use `U_scales` for mass" guidance in §4.3 (old version), §4.4's collapse formula, and every domain-balance calculation attempted on `U_scales`. See FINDINGS §12. | **Closed.** `evaluate_dimensional_collapse` rewritten to use `|Z_scaled[k, π(k)]|` (relation-level, permutation-corrected) via reconstruction-space share (`within_k/total`, FINDINGS §8) — see FINDINGS §17. `U_scales` no longer passed into collapse at all. |
| 80 | M3 §2, `evaluate_dimensional_collapse` | `ENTROPY_THRESHOLD=0.60` does not correspond to the stated target ("no community >0.6 mass"); the correspondence is also K-dependent and non-monotone (two distributions with identical max-share can give very different entropy). See §4.4 above for the numbers. | **Closed.** Direct max-share penalty implemented, ceiling-shape ported verbatim from `evaluate_socio_semantic_reality`'s `MAX_MONOPOLY` penalty (this file, Part B), threshold `MAX_SHARE_THRESHOLD=0.60` (same numeric value as `ENTROPY_THRESHOLD`, reused as the pre-existing target, not re-derived). See FINDINGS §17. |
| 81 | M3 §5.1, `evaluate_complete_solution` — aggregation | `collapse_pen` and `coherence_pen` are exactly `0.0` in all 12 tested cells (C1–C6 × K∈{2,4}, production settings). `sociological_penalty == semantic_pen` bit-for-bit throughout. Not because inputs are constant (`normalized_entropy` 0.808–0.995, `weakest_mean` 0.744–1.000) but because both thresholds sit below where any production fit in this grid lands. See §4.17. | **Partially superseded.** `collapse_pen` now fires on 2/12 cells post-ticket-79/80 fix (FINDINGS §17) — no longer always 0.0. `coherence_pen` is untouched by this session's work and remains exactly 0.0 in all 12 cells; still open. |
| 82 | M2, per-community domain balance | No mechanism currently constrains any individual community's semantic/social mix; only the global 50/50 reconstruction-loss weighting exists. v8's `binding_penalty` (per-community, differentiable) was lost in the softplus-era rewrite and not restored. See §4.18. | **Open — E2 IMPLEMENTED in code; the open question is now E3, whether the quantity it reads means anything on this corpus.** *(Status line corrected 2026-09-22: this cell previously opened "implementation not yet started" while also containing "E2: IMPLEMENTED" further down — self-contradictory. Implemented is correct; the D1-D3 design record that follows is kept unchanged.)* D1-D3 decided. The relation-level anchor-double-counting problem this row previously described is **superseded**, not solved in place — a facet-level formulation (domain is a facet property, not a relation property) makes it not arise: verified `art` has exactly 2 non-anchor relations in every config regardless of anchor count, so no anchor-count correction is needed. E1 answers the prior "currently unanswerable" question in §4.18 below: real per-community imbalance exists on a determined basis. **D2 (weighting): entity, re-tabulated** — materially larger and directionally skewed toward semantic-leaning vs. the equal-weighted pilot, traced exactly (not just suspected) to `auth`'s ~75% share collapsing the social-side averaging from 4 facets to ~1.7 (Herfindahl/Kish derivation, FINDINGS §21, near-exact match to observed spread). **D3 (`TOL`): decided at `0.15` for the toy corpus**, set from a measured multi-seed noise floor (median 0.144, comparable to the `dev_k` signal's own median 0.112) rather than the entity-weighted spread directly — FINDINGS §21; flagged for re-estimation at 22k-article scale. **Re-derived post-08-27-fix (tickets 86/87 Stage 0e): verdict held, kept at `0.15`** — noise floor and signal both shrank (median 0.144→0.120 / 0.112→0.093), widening rather than narrowing `TOL`'s margin; not re-tuned upward either, see FINDINGS §21. **E2: IMPLEMENTED** — both an in-loop differentiable term (`run_inner_solver`, weight `lambda_domain_balance` fixed at `0.0`, not Optuna-tunable — matches `lambda_l1`) and an outer-loop check (`evaluate_domain_balance`, new, summed into `sociological_penalty` unconditionally, active regardless of the in-loop weight) — both built on `U_prob`, not `Z_scaled`, after a separate pre-existing exploratory script's `Z_scaled`-based candidate was found exploitable via `U_scales`'s undetermined gauge freedom (ticket 79) — its own optimized proxy improved 30-40x while real membership imbalance worsened in 3/12 tested cells. Weight tested across {0.5,1,2,5,20,50,200,400} (incl. a rescaled higher-exponent variant), both `chunk12`/`chunk12v2` data: only 1/20 combinations cleared its own seed-noise floor, `weight=5` caused real non-convergence (down to 1/5 seeds). See §4.18 and FINDINGS §22 for the full evidence. **E3 (tickets 86/87 Stage 0e follow-up): `dev_k` carries no signal about true domain balance on this corpus — FINDINGS §25. The FORMULA IS NOT AT FAULT; the input is.** A planted-structure test (180 fits, synthetic data with this corpus's real degree sequence, real solver) finds `dev_k` flat against the truth: exactly-balanced worlds report ≈0.103, worlds containing a 90/10 mono-domain community report ≈0.101, detection 6-22%. A subsequent line-by-line audit found all three implementations correct, mutually consistent (7.5e-10 on `C6/K=4/T1`) and gauge-invariant as designed (0.00e+00 under ticket 79's transformation) — so this is a faithful interpretation of an input that does not identify the communities, not a defective formula, and the defect originates in corpus sparsity upstream of `chunk13v9.py`. Cause: fitted communities do not correspond to planted ones (recovery 0.31 social / 0.39 semantic at K=4 vs 0.25 chance), against a background of 44-45% of live entities having a total degree of exactly 1 (degree 0 cannot occur — "live" means at least one non-zero entry), rising to 50-55% among social entities; degree alone is not claimed as the mechanism, since recovery by degree is non-monotone and the argmax-based recovery metric is crude against a soft partition. The user's own sharpness hypothesis was tested separately and refuted (social/semantic row-max 0.80 vs 0.81; equalising changes the expectation by ≤0.002). **Note the outer-loop term is live on this signal today** (summed into `sociological_penalty` unconditionally). Toy-corpus scoped; motif structure not reproduced; re-derive at 22k scale. **Permutation-correction groundwork corrected and shipped:** FINDINGS §16's original "1 solid real conflict" (C5/K4 `art`) was itself a bug — the confidence re-filter that produced it forgot to re-apply leaf-exclusion, wrongly counting `S_Art_Journ` (touches the leaf facet `journ`) as a dissenting vote. Corrected: **zero confirmed real non-leaf conflicts anywhere in the grid.** `evaluate_dimensional_collapse` therefore corrects each relation independently and does not implement cross-relation conflict resolution — documented limitation, see FINDINGS §17. Criterion chosen (`structure_score > 1.0`) verified head-to-head against `chunk13v3.py`/`v4.py`'s original `diagonal_mass/hungarian_mass < 0.7` — 12/94 disagreements, 8 of them cases the older criterion would have wrongly "corrected" a genuinely mixed relation. **Toy-corpus calibrated throughout — re-derive at 22k-article scale before reuse.** |
| 86 | M2/M3, per-community mass ("ghost communities") | No mechanism exists to detect or address a community holding very low share of the model's total reconstructed mass — the third major open issue this session, alongside tickets 82 (domain balance, frozen at weight 0) and 78 (`lambda_l1`, frozen at 0), both pending 22k-scale re-derivation. User definition: primarily a mass-share property; domain/facet concentration are secondary, descriptive properties, not part of the definition. | **Open — measurement phase only, no mechanism proposed.** `community_share` (already computed inside `evaluate_dimensional_collapse`, previously only exposed as `max_share`) validated as the mass basis: exactly gauge-invariant under ticket 79's transformation (compensated case moved it ≤4.5e-8, an uncompensated control moved it 0.06–0.24, confirming the check has teeth) and unaffected by dead-entity contamination (exactly 0.0 change in every cell tested). A flat 2% mass threshold never fires anywhere in the full C1–C6×K∈{2..6}×T1/T2 grid (either data version); a `K`-relative threshold (`0.5/K`) does, rising with K, with 3 cells showing 2 simultaneous low-mass communities. Root cause: `S_Art_Auth`'s diagonal structurally concentrates on far fewer than K communities in every config/K/slice/data-version tested (likely its own data sparsity, 218–258 total ties, §11) — not ghost-specific. `auth`/`affil` collinearity (FINDINGS §4, extended to K=6) explains this in `C1` specifically (confirmed both data versions) but not `C3` (ruled out both data versions) — confirmed by an independent affiliation-removal pilot with a matching config split. A "mega-author-paper drives it" hypothesis was tested and not supported. `lambda_z_offdiag` (not outer-loop penalties, which are structurally excluded from training) materially inflates the measured collinearity magnitude, though not the qualitative config split or the `S_Art_Auth` concentration finding itself. See §4.22 and FINDINGS §23 for the full evidence. |
| 84 | chunk12.py, `compile_slice`/`build_*_csr` (upstream data generator, not `chunk13v9.py`) | `S_Art_Journ` and the 5 grammar relations (`M_Atom_Child` etc.) currently get no frequency/degree weighting at all, unlike `S_Art_Auth` (log-damped, ticket 63) and the 3 anchor relations (tf-idf weighted). Measured degree concentration in all 5 grammar relations is comparable to or worse than `S_Art_Auth`'s already-damped case — `M_Atom_Child` (13.0×/16.6× row max÷mean, T1/T2) is the worst in the whole topology, currently unaddressed. Connects to §9's already-documented, unresolved "ubiquitous semantic elements... structurally disfavoured" limitation. | **Phases 1-4 executed on the toy corpus; new versioned data exists but is NOT the production default.** Full record: `PhD_CNMF/plans/ticket84-grammar-hub-downweighting.md`. Design (Opus) then independent triangulation (Sonnet) settled D1-D8: **damping formula** — reuse `build_log_damped_row_csr` verbatim (Counter-of-1s), zero new formula; **scope (D8, revises the original "all 5" framing)** — only `M_Atom_Child`/`M_Fringe_Cousin` (atom-rooted, same ubiquity argument as `S_Art_Auth`) and `M_Cousin_Child` (bespoke justification — row degree there measures *context genericness* for interpretation, not ubiquity; verified `dummy_cousin` predicate structures are 2× overrepresented in the high-degree tail) damped; `M_Child_Parent`/`M_Cousin_Parent` left untouched (recurrence there plausibly reflects genuine synthesis, not noise); **`S_Art_Journ` deferred entirely** (D4 — needs new `dfreq_global['journ']` collection + a column-keyed idf variant, contra the original briefing's "low risk" claim, corrected in §4.21 above). **D5 (§9 link): RESOLVED, user-confirmed — struck.** `U_prob`'s L1 row-normalization discards row scale, so a row-rescaling mechanism cannot address a row-*shape* limitation; both independent passes recommended removal, no dissent, user confirmed. This only removes the claim that ticket 84 addresses §9 — §9 itself (§9 below) is untouched and remains its own, separately unresolved pipeline limitation. Phase 1 (Tier-0, read-only): **PASS**, all 6 metrics, degree-1 fragmentation-guard ceiling set from measurement (91-96% of population share, not guessed). Phase 2: `diagnostic_blocks.py` `_cache_key` now includes an input-data content hash, namespaced not invalidating (379 pre-existing cached fits untouched). Phase 3 (paired-seed fit validation, 240+ fits, corrected for a real cross-config-pooling bug found mid-session — see the plan file): **genuinely mixed** — 3 of 6 target (facet, slice) cells moved the predicted direction, 3 didn't; 2 of 6 clear the seed-noise floor with statistical confidence, one in each direction. **Held, not chased further on this corpus** (user decision) — 2 of 3 wrong-direction cells don't clear the noise floor (plausibly just noise); the one exception is small; the noise floor itself is comparable to the effect size throughout (consistent with FINDINGS §21). **`cousin_he`/T2 precision follow-up (tickets 86/87 Stage 0e): resolved.** Its "confirmed" status was the more fragile of the two, resting on a 5-seed SD estimate on the thinnest sample (`M_Cousin_Child` active in only 2/6 configs). Extended to 15 seeds and re-run on post-08-27-fix data: Δρ = −0.242, SD tightened to 0.113 (not widened), now clears 2×SD comfortably (≈2.15×) — on the old pre-fix data the same extension had instead pulled it *below* the bar (ratio fell to 1.7×), so this specifically closes that fragility rather than just re-confirming it. Headline Phase 3 tally unchanged (3/6 correct direction, 2/6 confirmed). Full numbers: FINDINGS §21. Phase 4: `chunk12v2.py` created (copy of `chunk12.py`, `chunk12.py` itself untouched — verified nothing references it by filename), writes to new `_v2`-suffixed pickles (production pickles never touched), null-rebuild verified clean (maps identical, all untouched relations byte-identical, all 3 damped relations match the validated transform exactly, both slices). `diagnostic_blocks.SLICE_PATHS` gained additive `'T1_v2'`/`'T2_v2'` entries — **not** the default `'T1'`/`'T2'`. **Whether `_v2` data ever becomes production is a separate, later, not-yet-made decision.** One named open item for the 22k-scale rebuild: `fringe_atom`/T2's wrong-direction result isn't explained by T1-being-thinner alone (it's the *better*-resourced slice) — flagged for a specific re-check, not just a re-run of the aggregate test. **Follow-up (D4 journal-resolution correctness):** a real bug in the original resolver (checked only `primary_location`, not the full `locations` list) was found and fixed; 1 of 49 previously-unresolved articles corrected (T5→JMLR), the rest confirmed genuinely unresolvable (an OpenAlex data gap, not a script defect). `venue_type` column added to `articles.csv`; `known_repository_sources.json` created; both `chunk12.py`/`chunk12v2.py` now read `REPO_JOURNAL_IDS` from it. Rebuilt both — verified zero effect on the fitted data, traced to none of the corrected articles being part of this corpus's valid cross-section (absent from `corpus_curated.sqlite`, traced through `corpus_text.csv`→`corpus_raw.sqlite`→postprocessing, where all 17 of their sentences failed the core-structure requirement). See §4.23 and FINDINGS §24 for the full record, including a process-safety incident (recovered from a NAS snapshot, no data lost) and the new `SESSION_PROTOCOL.md` rule it produced. |
| 91 | M4 §S4/§S5 + post-run analysis — model selection | **New 2026-10-01, after the first full production run (FINDINGS §27).** No rule exists for choosing a preferred model from the archived Pareto fronts; Module 4 stops at archiving and stability. An informal pick made after seeing the results (highest K with any stability-verified model, then lowest `math_loss`) was withdrawn by the owner as an after-the-fact choice. Facts any rule must handle: hypervolume prefers the highest K in 4 of 6 configs, yet the stability check aborts for every archived model at C3 K=5/6 and C4 K=5/6; 70 of 202 archived models have no stability score; hypervolume uses a per-config reference point, so it cannot rank models across configs; Track A's floor is about 0.17, not 0. | **[IMPLEMENTED 2026-10-01, v9.3]** `select_models.py` applies the rule after the merge. Thresholds are parameter-free: a model qualifies if all 10 stability seeds converged and both tracks exceed the largest chance-level score of that model's own entity-shuffled pairs, computed in Section 5 (ticket 95); `--margin` can require extra excess. Knee = model closest to (0,0) after rescaling both objectives to [0,1] over the qualifying models. *(Original status kept below.)* **Open — owner decision needed, rule to be fixed before results are re-read.** **Decided 2026-10-01: hypervolume selects K only within one config, never across configs** (see ticket 93 — a config's own hypervolume reference point is not comparable to another config's). **Fix scheduled 2026-10-01, queued for implementation, not yet built.** Rule for the
within-config selection step (to be added after §S5 stability, not inside `chunk13v9.py`'s
existing phases): (1) qualify a model only if all 10 stability seeds converge AND BOTH
Track A and Track B clear a threshold the owner sets — not Track B alone (FINDINGS §28:
r(A,B)=0.75, not interchangeable, and the largest divergences are all Track B measurement
higher, plausibly because cosine-on-non-negative-vectors has its own floor above 0 the way
Track A's JSD floor (≈0.17) does — unverified, flagged in FINDINGS §28 for a planted-null
check before trusting Track B alone); (2) among K values with at least one qualifying
model, take the highest hypervolume; (3) within that K, take the knee of the
`math_loss`/`sociological_penalty` front rather than the lowest `math_loss`. Open
sub-questions: threshold values; whether hypervolume should choose K at all, given that it
still rewards the capacity effect `math_loss` has (§4.6). Open sub-questions: threshold values; whether hypervolume should choose K at all, given that it still rewards the capacity effect `math_loss` has (§4.6); how to compare configs. `summarize_preferred_models.py` (execution dir) lists every archived model per config with its penalties and stability, without choosing. |
| 92 | M3 §5.2 `objective()` / M4 §S2-S4 — duplicate trials | **New 2026-10-01.** The search space is one number (`lambda_z_offdiag`; `lambda_l1` fixed, K fixed per study) and every trial uses the same seed (`MASTER_SEED`), so a repeated value reproduces an earlier fit exactly. NSGA-II repeated earlier values in 1,865 of 6,130 completed trials (30.4%) in the 2026-09-30 run. **[CORRECTED 2026-10-02, FINDINGS §32]** The cause is not NSGA-II repeating values: the deep dive constructs a new `NSGAIISampler(seed=MASTER_SEED)` on the same study, so its random stream restarts and replays the scout's draws in order (v9.4: every duplicate is trial n = trial n − scout length; no duplicates in K values without a deep dive). The duplicate-reuse fix below remains correct and makes the replay nearly free. Effects: about 30% of compute wasted; the "100 usable trials" budget counts copies; Pareto fronts contain duplicates (C3 K=4: 20 points, 10 distinct; C3 K=6: both archived models are the same model), so archive counts and stability pass rates partly count copies. | **[IMPLEMENTED 2026-10-01, v9.3]** As specified below; also the attempt cap now counts only non-duplicate (fitted) trials, with a hard cap of 10x on all trials so a sampler stuck on repeats cannot loop forever. Unit-tested: an enqueued repeat returned the earlier values instantly with `duplicate_of` set. *(Original status kept below.)* **Fix scheduled 2026-10-01, queued for implementation, not yet built.** Decided against
modifying the NSGA-II sampler itself (would change its actual search dynamics, untested,
for no benefit beyond what the simpler fix gives). Instead, a single detect-before-refit
mechanism inside `objective()` covers (a)+(b)+(c) together: before calling
`run_inner_solver`, look up whether a COMPLETE trial in the same study already used this
exact `lambda_z_offdiag` value; if so, skip the fit and return that trial's cached
`(math_loss, soc_penalty)` directly (closes (a)), and set
`trial.set_user_attr("duplicate_of", <original trial number>)`. The scout/deep-dive
"usable trials" counting loops (M4 §S2/S3) then need one added clause —
`and not t.user_attrs.get("duplicate_of")` — so a duplicate (still `state==COMPLETE`)
doesn't count toward the 100/200 budget, automatically giving each study 100/200 genuinely
distinct fits (closes (b)) with no separate bookkeeping. The §S4 archiver filters the same
way before building its Pareto-front selection (closes (c)). Precedent: this is the same
cache-and-shortcut pattern `diagnostic_blocks.py`'s `fit_or_load()` already uses elsewhere
in this project, not a new mechanism. Changes the trial sequence (duplicates now return
instantly instead of after a multi-second fit), so a rerun will not be bit-comparable with
the 2026-09-30 run. |
| 93 | M1 §1.2 `get_active_facets` + M4 (every section) — cross-config comparison | **New 2026-10-01.** C1-C6 are not variations of one model: each fixes a different set of semantic relations (`sem_keys`, 4-6 of them, no two configs identical) and a different anchor count (1 or 2), while the 3 social relations are the only thing held fixed across all six (`get_active_facets`, chunk13v9.py:113-151). So `math_loss`/`sociological_penalty` at matching K differ in *what is being reconstructed*, not only in how well — a lower `math_loss` in one config over another is not evidence of a better model of the same target, since each config scores its own, different reconstruction task. Module 4 already runs scout/deep-dive/archive/stability entirely per-config, in an independent loop over `CONFIG_IDS`; nothing in the code compares configs to each other, and `merge_chunk13_reports.py` is pure concatenation, not selection. Hypervolume cannot fill this gap either — its reference point is computed per config (ticket 91). | **Open — no valid method exists yet; flagged rather than guessed at.** The one part of the model every config shares (the 3 social relations, `S_Art_Auth`/`S_Auth_Affil`/`S_Art_Journ`) is the only basis for a fair comparison; a semantic-relation difference is not. A held-out link-prediction score restricted to just the social relations (§10's proposal, not built, would need this scoping) is the candidate approach, not a `math_loss`/hypervolume comparison on the full model. Until built, do not rank configs against each other on any existing number.
**[IMPLEMENTED 2026-10-01, v9.3]** `_reference_point` now carries `"scope": "within_config_only"` and the computation site has the comment. *(Original note kept:)* **Lightweight code fix scheduled 2026-10-01, queued, not yet built**, to prevent accidental
misuse rather than to solve the comparison itself: label `scout_methodology_report.json`'s
`_reference_point` field explicitly as per-config (e.g. rename to
`_reference_point_not_comparable_across_configs`, or add a `"scope": "within_config_only"`
sibling key), and add an in-code comment at the `ref_point` computation site in
`run_adaptive_grid` (M4 §S2) stating hypervolume values from different configs must never be
compared. No downstream code currently compares them, so this is a guard against a future
mistake, not a fix to existing behavior. |
| 94 | M3 `describe_solution`; M3 §5.2 `objective()`; M4 §S4 archiver — per-community detail logging | Only scalar aggregates were saved, so the two parts of `semantic_pen` and the per-community vectors had to be recomputed from saved tensors (FINDINGS §29). | **[IMPLEMENTED 2026-10-01, v9.3]** `socio_semantic_parts` returns (Penalty_A, Penalty_B); `community_share_vector`, `coherence_vector`, `domain_balance_rk` expose the vectors behind collapse, coherence and domain balance (refactor verified exact: max difference 0.0 over 20 random archived models). `describe_solution` logs `item_attribution_pen` (Penalty_A), `shared_term_concentration_pen` (Penalty_B; the term "hoarding" is retired as misleading), their `_weighted` versions (ticket 100), `community_share`, `coherence_by_community`, `domain_rk`, `domain_rk_weighted` and `unengaged_live_entities`, per trial (user attrs) and per archived model (`solution_detail`). Logging only: nothing enters the objective. |
| 95 | M4 §S5 stability — seed counting and chance level | The check aborted at the first non-converged seed (70 of 202 models had no score), and scores were read against a theoretical floor (0.17) far below real chance agreement. | **[IMPLEMENTED 2026-10-01, v9.3]** All seeds run; `stability_seed_log` and `stability_seeds_converged` are recorded; consensus is computed over converged seeds (if at least 2). For every seed pair a chance-level pair is also scored (second fit's entity rows shuffled within each facet), giving `chance_mean`/`chance_max` per track and `stability_qualifies` (all seeds converged and both tracks above their chance maximum). Measured chance level: FINDINGS §30. |
| 96 | M1 `EXTENDED_EPOCHS`; M3 §5.2 `objective()`; M4 §S4, §S5 — epoch cap for promising trials | Trials still improving at the 2,000-epoch cap were flagged non-converged and excluded, emptying C2/K=5's front and failing whole stability checks (C3/C4 K=5). | **[IMPLEMENTED 2026-10-01, v9.3]** A trial unconverged at `INNER_EPOCHS` that no converged trial in its study dominates is refitted with `EXTENDED_EPOCHS = 8000` (exact continuation: the cap only bounds the loop); its `epoch_cap` is recorded and the archiver re-runs with it. All stability refits use `EXTENDED_EPOCHS`. Evidence: FINDINGS §30 (C2/K=5 front trials converged at 2,025-2,039 epochs; C4/K=5 at 2,395-2,472; stability seeds of failed C3/C4 K=5 models converged 10/10 by 2,876). **Owner confirmed 2026-10-02**: this definition (non-dominated by any converged trial) and the 8,000 cap are kept as-is — the longest epoch count actually observed (2,876) comes from a small, non-exhaustive sample (2 of 20 config/K cells tested, and partly measured on incline rather than CSF, ticket 101), too thin to justify tightening the cap; the cap only bounds a safety-valve case since the real early-stopping criterion decides actual length regardless, so lowering it would risk truncating a genuine slow convergence without saving compute on the already-small extended set. |
| 97 | launcher | Python buffered stdout, so logs looked frozen for hours. | **[IMPLEMENTED 2026-10-01]** `python -u` in `submit_chunk13v9.sh`. |
| 98 | M4 §S4 archiver — thin fronts and deep-dive status | The archiver keeps models for every K, including K values that got no deep dive and fronts of one distinct model. | **[IMPLEMENTED 2026-10-01, v9.3]** All K are still archived (the ticket 91 rule needs every K); each `experiment_manifest.json` records `deep_dived` and `thin_front` (fewer than `THIN_FRONT_SIZE = 3` distinct models). |
| 99 | M4 `K_LIST` | K=6 converged in only 1 of 6 configs (FINDINGS §27). | **[IMPLEMENTED 2026-10-01, v9.3]** `K_LIST = [2, 3, 4, 5]`; `PIPELINE_VERSION = "v9.3.t1_v2"`, so the next run writes to a fresh `results/v9.3.t1_v2/`. |
| 100 | M3 `compute_weighted_membership` — memberships on unused community columns | `U_prob` row-normalises `U_norm`, whose columns all have unit norm even when a community column carries no reconstruction mass. "Dead" is a column-level (community) property, checked once per column against the `Z` matrices touching that facet, independent of any entity; the artefact itself appears per row, because `U_prob` normalises each entity's row across all K columns without knowing which are dead. In C1/K=3/trial_0052 atom community 0 has an all-zero row in `Z['M_Atom_Child']`, so 160 of 300 live atoms (e.g. "computational", raw row [0.0048, 3e-7, 3e-6]) have their tiny live-column floor-noise outweighed by the dead column's own floor-noise, and read as ~0.999 community 0 once row-normalised. Every `U_prob`-based measure (Penalty_A/B, domain balance, Track A, the profiler) inherits this. Across all 202 models such fully-dead columns are rare (2 models for core atoms, 4 for fringe atoms, 6 for affiliations), but severe where present; a broader, smaller effect from weakly-engaged (not fully dead) entities is not yet separately surveyed. | **[DECIDED 2026-10-02, owner] Adopt weighted membership for the objective** — Penalty_A, Penalty_B and domain balance's `r_k` switch from `U_prob` to `compute_weighted_membership`'s output. Owner's reasoning: the original approach was vulnerable to exactly this empty-column case, and the weighted version measures what can genuinely be measured; the residual gap (below) is a real limitation to flag, not a reason to keep the old measurement. **[IMPLEMENTED 2026-10-02, v9.4]** `evaluate_complete_solution` computes `compute_weighted_membership` once and passes it (with presence masks restricted to engaged entities) to `evaluate_socio_semantic_reality` and `evaluate_domain_balance`; the dormant in-loop domain-balance term (`_db_domain_share`, weight 0) uses the same weighting in torch (`_column_weights`, detached). `describe_solution` still logs both measurements: unsuffixed keys = old `U_prob` measurement (for comparison with v9.2/v9.3), `_weighted` = what the objective now uses. Verified on 20 random archived models: `semantic_pen` equals the mean of the weighted parts exactly; collapse/coherence unchanged; `semantic_pen` differs from v9.3 in 20/20 (expected). *(Decision text kept:)* ~~Not yet wired in — queued.~~ Changes the objective (not bit-comparable to v9.3's archived models once built). **Flagged residual, not solved by the switch:** entities with no weight on any live column are marked "unengaged" and excluded entirely from the per-community penalties rather than measured — honest (no false confident label), but still not a measurement; how much of a facet this affects beyond the fully-dead-column cases above is unchecked. Separate, still real after the fix: 21% of structurally shared semantic entities are put above 0.9 in one community, and `lambda_z_offdiag` is no consistent lever on it (FINDINGS §30), so outer-loop reweighting cannot fix it — see ticket 102. |
| 101 | launcher; `run_manifest`; `check_cross_machine.sh` — cross-machine reproducibility | Fits are bit-identical on one machine but not across CPU types: CSF-archived C1/K=3/trial_0052 had math_loss 0.84493 (1,432 epochs), an incline refit 0.84480 (1,450). Forcing the instruction path on incline changed the result (AVX-512 0.84480, AVX2 0.84479, default 0.84479). | **[IMPLEMENTED 2026-10-01, verification pending]** Launcher sets `ATEN_CPU_CAPABILITY=default` and `MKL_CBWR=COMPATIBLE`; `run_manifest` records host, CPU model and arithmetic settings. `check_cross_machine.sh` (4-task array) runs one fixed fit; incline reference under these settings: math_loss 0.8447861671447754, 1,452 epochs (v9.3). **v9.4 (2026-10-02):** the default fit now includes the concentration term (ticket 102), so the reference for `check_cross_machine.sh` is math_loss 0.8629798889160156, 770 epochs (incline35, Xeon Gold 6326); with `lambda_conc=0` v9.4 still gives the v9.3 value exactly. See also ticket 104 (import order changes fits). If CSF nodes match it and each other, results are portable; if not, record per-node values and treat cross-machine differences as expected noise. |
| 102 | M2 `run_inner_solver` — differentiable shared-term concentration term | **New 2026-10-02, design sketch only, nothing built.** Penalty_B (ticket 94) and its weighted form (ticket 100) are outer-loop: computed once after a trial finishes, never seen by Module 2's gradient descent (§4.1's Epistemic Boundary). So no reweighting of Penalty_B inside `sociological_penalty` can change what any single fit actually does — it can only prefer one already-fitted trial over another drawn from the same `lambda_z_offdiag`. If every trial at a given lambda concentrates shared terms the same way, outer-loop scoring has nothing better to select (FINDINGS §30: `lambda_z_offdiag` is not a consistent lever on this). Reducing the concentration itself needs a term inside the inner loss. | **[IMPLEMENTED 2026-10-02, v9.4; calibration and evidence FINDINGS §31]** Loss added to `run_inner_solver`: `LAMBDA_CONC * mean_i max(0, CONC_GAMMA * s_i - H(p_i))^2` over live entities of `CONC_FACETS` (core_child_he, cousin_he, core_atom, fringe_atom). `p_i` = the entity's reconstruction-weighted membership (ticket 100; column weights detached, so spreading onto an unused column cannot satisfy the term); `H` = entropy normalised by log K. `s_i` = normalised entropy of the community distribution the entity inherits from the articles that use it (articles' weighted membership pushed down the raw relations, Penalty_B's propagation), computed once at epoch `CONC_WARMUP` from detached values and then frozen. One-sided floor: niche entities (low `s_i`) are untouched; an entity is pushed only when its spread is below `CONC_GAMMA * s_i`. Entity set fixed at the freeze and not gated by model mass (no draining escape route). Settings, fixed and not Optuna-tunable: `LAMBDA_CONC = 0.1`, `CONC_GAMMA = 0.8`, `CONC_WARMUP = 300`; `LAMBDA_CONC = 0.0` reproduces v9.3 exactly (verified). **Early stopping changed with it:** while the term is on, no stop before warm-up + 21 epochs, and the relative-change test must pass for reconstruction as well as for the total loss (otherwise reconstruction rising while the term falls looks flat: grid mean recon cost +1.4% -> +0.5% with the fix). Logged: `raw_conc_loss`, `conc_settings` (diagnostics, trial user attrs, model metadata); settings in `environment_metadata.json`. `PIPELINE_VERSION = "v9.4.t1_v2"`. Effect at these settings (20 config/K cells x 5 seeds): shared-but-exclusive entities 25% -> 3% (graph measure), 49% -> 19% (independent abstract-text measure); recon +0.5% mean; all fits converged; article reassignment and entity mass loss within seed-to-seed variation; stability margin over chance shrinks by roughly a fifth. **Known cost, open: ticket 103** (genuinely niche words spread). **Two errors in the original sketch below, corrected 2026-10-02:** (1) Penalty_B's monopoly threshold is `MAX_MONOPOLY = 0.85`, not 0.60 (0.60 is the collapse threshold `MAX_SHARE_THRESHOLD`); (2) the structural entropy is not computable from raw matrices alone: it propagates the model's own article memberships, hence the warm-up-and-freeze design. *(Original status kept:)* ~~Open — sketch, not designed, not tested, intentionally deferred to next session.~~  Candidate direction, following the existing `lambda_domain_balance` precedent (§4.18 — an in-loop differentiable counterpart to an outer-loop check, same pattern): the structural entropy Penalty_B already computes per entity (from the fixed raw relation matrices, not from trainable parameters) could be precomputed once per config and used as a fixed per-entity weight inside a new differentiable penalty added to the inner loss every epoch — conceptually `lambda_shared * sum_entities(structural_entropy[entity] * (max_k U_prob[entity,k] - threshold)_+^2)`, alongside the existing sparsity/z-offdiag terms. Needs: the exact differentiable form derived and checked against real gradients; a test for whether it actually reduces concentration or just evacuates mass the way `lambda_l1` did without fixing row concentration (tickets 77/78 — the precedent this must not repeat blindly). |
| 103 | M2 concentration term (ticket 102) — niche words spread | **New 2026-10-02 (FINDINGS §31).** An independent check against the 25 T1 abstracts (does the word literally occur, Porter-stem match; text distribution = community make-up of the abstracts containing it, using each fit's own article memberships) shows a cost the graph-based checks cannot see. Of about 67 atoms per fit whose abstracts lie at least 90% in one community, the share the model spreads below 0.6 rises from 10% (no term) to 16% at the production setting (0.1/0.8), significant in 9 of 20 cells, and to 25-43% at higher weights. Probable cause (inferred, not tested): `s_i` comes from the hyperedge graph, where a word inside a phrase that recurs across many articles (a widely used parent hyperedge) inherits that phrase's spread, so the graph calls it shared although its own text occurrences are local. | **Open — limitation accepted for the v9.4 run, not fixed.** The production weight was chosen low partly for this reason (above λ≈0.3 gains on shared words flatten while niche errors climb steeply). Candidate fix, untested: compute `s_i` over shorter, more direct paths (atom -> child hyperedge -> article) so broad parent phrases do not make local words look shared; needs its own small grid with the same text check. Limits of the evidence: 25 abstracts, atoms only (hyperedges cannot be matched to text this way), 24-26% of atoms not found in any abstract (parser leftovers such as `-`, lemma forms the stemmer misses). |
| 104 | every script that loads `chunk13v9.py` — import order | **New 2026-10-02.** Importing numpy before torch changes fits: C1/K=3, seed 42, `lambda_conc=0`: math_loss 0.8446382880210876 / 1,476 epochs with numpy imported first, 0.8447861671447754 / 1,452 with torch first or nothing first; reproducible run to run (bisected: `json`/`glob`/`random` pre-imports have no effect, numpy does). Presumed cause: numpy and torch ship different BLAS/OpenMP runtimes and the first one loaded serves both (not traced). | **Recorded; production unaffected.** `chunk13v9.py` imports torch before numpy (comment added at the imports) and the launcher runs it directly, so pipeline fits are consistent. Scratch scripts that imported numpy first (the 2026-10-02 ticket-102 grid, last session's `refit_cell.py`) produced fits that are internally consistent but not bit-identical to pipeline fits, the same as a seed change. Rule: any script meant to reproduce a pipeline fit exactly must import torch (or the module) before numpy. |
| 105 | new `chunk13v10.py` — temporal extension (T1 → T2 soft prior) | **New 2026-10-06.** §10's planned temporal step, modelled on Lin et al. 2011 (MetaFac, §6 MFT). Owner decisions: K free in T2 with partial matching; prior on persisting entities' weighted membership, not on community profiles (departure from the article, justified in §4.25); prior from each config's selected T1 knee model. | **Open — design decided, nothing built.** Full design, mathematics check, spaces table and expected-behaviour table: §4.25. Tests T0–T6 listed there; nothing is claimed about the prior's behaviour until they are run. **[UPDATE 2026-10-07]** Built (`chunk13v10.py`); T0, T1, T1b pass; T2 (real toy T2, with and without atoms) and T3 (hard-partition planted worlds) run; the match's chance test corrected; consensus prior and confidence weighting added as test arms; path sensitivity to rounding found; calibration redesigned (soft planted truth, profile-based measures, diagnosis first). Not yet calibrated, no production run. Details: §4.25 update. |
| 106 | chunk12v2.py `idf_global` (upstream; also the future M1 builder) — cross-slice information | **New 2026-10-06.** idf for the three anchor relations is computed from document frequencies pooled over T1 and T2 (`chunk12v2.py` L136, L282–284, N = 61). T1's matrices therefore depend on T2 articles, which an online temporal method (ticket 105) should not allow. | **Open — not fixed on the toy** (negligible there: 99% / 88% / 86% of parent / child / cousin hyperedges have df = 1, §4.21). For the full-scale builder, compute idf per slice or cumulatively up to the slice. Related open choice: for three slices, chain (T1→T2→T3, the article's method) or cumulative history. |
| 107 | new `chunk12v3` (toy successor of `chunk12v2.py`; design for the full-scale M1) — representation | **New 2026-10-12/13.** Owner: represent everything as hyperedges and stop modelling single words as entities; try it together with the temporal extension (ticket 105). | **Open — design in progress, nothing built.** Decided (owner, 2026-10-13): one merged child-level hyperedge facet (child + cousin, ID = word set without role) driven by child×parent (relation; parent kept as a facet), child×article (relation) and word similarity (graph regulariser); social side compared in two approaches — (1) author facet: author×article, author×affiliation, article×journal; (2) no author facet: article×article (shared authors), article×affiliation (per byline), article×journal. Test on a sample of the full-scale corpus, slices open. Rejected/deferred options, temporal-extension observations and open questions (slices, comparison criteria, weighting): `plans/ticket107-m1-chunk12v3-design.md`. **[UPDATE 2026-10-15]** Slices decided (2020/2021). Comparison criteria refined (matched cosine between approaches against a within-approach ceiling; Dirichlet draws only for planted calibration); cell-wise hold-out used at least in the trial; K-selection literature check and open points (folds, T1→T2 order, planted worlds): design doc §5 item 2 and §6.7. |

### Recently closed (verify before trusting)

| # | Fix |
|---|---|
| 2 | `from sympy import python` — **had regressed** (was still present, `sympy` confirmed not installed → `ModuleNotFoundError`). Now actually deleted. Also removed the separate `from ...chunk13v8 import U_prob` (dead: `U_prob` is always computed locally via `compute_probability_distributions()`); this was a distinct import from ticket 2's, tolerated during earlier fix passes but now removed entirely since nothing needs it. |
| 47 | `WFG` → `compute_hypervolume` — **had regressed** to the old class-call pattern; see §4.14. |
| 30/31/32/51 | Completed `evaluate_complete_solution` body; deleted orphaned module-level call blocks in M3 S5 and M4 S5; corrected `params=` keyword and 3-value unpack. **Ticket 31/32's unpack bug had regressed a second time** at the §5.2 `objective()` call site (5-value unpack of a 3-value return) — subsumed by ticket 69's consolidation, which removes the unpack entirely. |
| 44 | Facet-name comparison via `get_required_facets()` |
| 8/39/55 | `RELATION_MAP` and topology consolidated into Module 1 |
| 38 | Wrong C2 topology deleted with `CONFIG_SWITCHBOARD` |
| 40 | Config-specific `anchor_keys` now used instead of `ALL_POSSIBLE_ANCHORS` |
| 42/5/10 | Single `load_and_validate_data` in Module 1 |
| 59 | `K_LIST` changed to `[2, 3, 4, 5, 6]` — see §4.6. |
| 63 | Confirmed (not a code change): mega-hub damping for article-author ties lives upstream in chunk12's `build_log_damped_row_csr` (chunk12.py:291-307 — **[SUPERSEDED, 2026-09-23: now chunk12.py:324-340 after ticket 84 D4's REPO_JOURNAL_IDS refactor, §4.23; mechanism unchanged, see §11]**), applied to `S_Art_Auth` specifically (chunk12.py:328, now line 360-361). 13v9 does not need its own damping logic. See §11. |
| 65 | `CONFIG_IDS` includes `'C6'`; `get_active_facets('C6')` returns valid `sem_keys=['M_Atom_Child','M_Child_Art','M_Cousin_Art','M_Fringe_Cousin','M_Cousin_Parent','M_Child_Parent']`, `anchor_keys=['M_Child_Art','M_Cousin_Art']`, all present in `RELATION_MAP`. Smoke-tested end-to-end (K=3, 2 trials, 5 epochs) — passed, exercised the ticket 64 fix specifically since C6 is dual-anchor. |

---

### "UDSR" investigation (Test 2) — historical-record correction + findings

A prompt this session referred to a "ubiquity-discounted L1" mechanism ("UDSR") as
something "we removed" from the pipeline. **That framing does not match what's on disk.**
Grepped every `chunk13*.py` version (v2 through v9, v8.1, `chunk13soc1.py`,
`chunk13_metafac.py`) for `UDSR`, `ubiquity`/`discount`, and `idf` — the only near-hit is
`chunk13.v8.1.py:27`, `DECODER_PATH = os.path.join(WORKSPACE_TOY,
"outputs/Star_epistemic_decoders_global.pkl")` — a path constant that is **defined and never
referenced again anywhere in that 207-line file**. `chunk12.py:360`'s comment
(`# [!] EXPORTED: 13v8 will use this for the Doxa Tax Exemption`) confirms the *intent*
existed upstream, but no version of chunk13 — including v8.1 itself — ever implements an
idf-weighted or ubiquity-discounted L1 term. **This was planned and stubbed, not built and
removed.** `chunk13v9.py` has zero references to `idf`, `decoders`, or any pickle other than
the T1/T2 matrices pickles — confirmed both by grep and by a runtime check against the loaded
module source in Test 2's script.

**Test 2 results** (using the `lambda_l1=0.75` and `lambda_l1=74.6` runs from ticket 77's
Test 1; `idf_global` loaded from `Star_epistemic_decoders_global.pkl`, keyed exactly like
`U_prob` — `{facet: {entity_index: idf_value}}` — for the 5 semantic facets):

| facet | ρ(idf, row-max) @ λ=0.75 | ρ @ λ=74.6 | n live w/ idf |
|---|---|---|---|
| `core_atom` | −0.177 (p=0.002) | +0.029 (p=0.61, n.s.) | 300 |
| `core_child_he` | +0.168 (p=0.031) | +0.075 (p=0.34, n.s.) | 166 |
| `cousin_he` | +0.258 (p=0.0002) | −0.108 (p=0.12, n.s.) | 210 |
| `fringe_atom` | −0.279 (p<0.0001) | −0.090 (p=0.12, n.s.) | 307 |
| `parent_he` | undefined (constant input) | undefined (constant input) | 63 |

`parent_he`: all 63 T1-live entities share the *exact same* `idf_global` value
(4.4177 — confirmed directly, not a script bug: the facet only has 2 unique idf values across
all 160 global entities, and by chance/construction all T1-live ones fall in the same bucket).
Spearman is undefined here, not weakly correlated — flagging so it isn't misread either way.

**Interpretation, per the prompt's own framing:** the correlations are weak, inconsistent in sign
across facets, and **none are significant at λ=74.6** (all four |ρ| < 0.11, p > 0.1). At
λ=0.75 two are nominally significant but small (|ρ| < 0.28) and **opposite in sign between
facets** (`core_atom`/`fringe_atom` negative, `core_child_he`/`cousin_he` positive) — i.e. in
some facets ubiquitous entities skew toward *higher* row-max, in others toward *lower*, with
no consistent direction. This doesn't cleanly satisfy either of the prompt's two READ
branches ("ubiquitous=low, niche=high, vindicated" vs "ubiquitous=high, hoarding") — the data
doesn't show a clean pattern either way at this sample size (n≈14-307 per facet, only 5
semantic facets, single K/config/slice). **The correlation shift λ=0.75→74.6 is toward zero
almost everywhere** (`core_atom` +0.21, `fringe_atom` +0.19, `core_child_he` −0.09,
`cousin_he` −0.37) — consistent with ticket 77's Test 1 finding that high `lambda_l1`
flattens row-max broadly rather than selectively; a term that flattens indiscriminately can't
selectively fix hoarding even if hoarding existed. **This does not resolve whether UDSR-style
weighting is needed** — it wasn't tested (no such term exists to test), and the existing L1 +
Doxa-check-only architecture is neither vindicated nor indicted by this data. Full per-entity,
per-facet numbers (20 most ubiquitous / 20 most niche, no aggregation) in
`diagnostic_results/test2_udsr_ubiquity.json`.

---

## 9. Known Limitations

- **Non-convexity.** CNMF has many local minima. Current mitigation is NNDSVD initialisation
  plus fixed seeds. Multi-start, lambda annealing, and BCD-style Z updates are discussed but
  not implemented.
- **Shared semantics.** Ubiquitous semantic elements that should load ~1/K across all
  communities are structurally disfavoured — NMF's winner-takes-all tendency plus the
  `z_offdiag` penalty (which suppresses the cross-community coupling that would naturally
  carry shared-element signal) both push against it. Unresolved. **[Added 2026-09-24]** chunk12's
  idf weighting on the three anchor relations is a third push in the same direction, and is
  flagged for a theory decision before the 22k rebuild — see §4.21, "Open design question for
  the 22k rebuild".
- **Config C1** has a single anchor (`M_Parent_Art`, 63 non-zeros — see §11), so its entire
  semantic initialisation tree roots at one weak SVD. Expect weaker initialisation quality
  and weaker scout-phase hypervolume than C2/C5/C6 (all dual-anchor). **This is the point of
  the comparison, not a bug to fix** — see §4.15. Do not add special-casing for C1.

---

## 10. Planned Extensions (not yet implemented)

Recorded as intent, not as contracts. Current code does **not** implement any of this —
`PIPELINE_VERSION` marks this as `time_slice_1` only. T2 data (`Star_extended_matrices_t2.pkl`)
exists on disk (§11) but nothing in the pipeline currently loads it.

### Temporal slices (T1 → T2)

> **[UPDATED 2026-10-06]** Design decided as ticket 105, §4.25 (prior on entity membership, K
> free with partial matching, prior from the T1 knee model); not yet built. The intro above is
> also stale: `PIPELINE_VERSION` is now `v9.4.t1_v2`, and T2 can be loaded with `--data`.

When the chronological loop is built, the output of slice T1 will be passed into the T2
solver as `U_prior`, and the temporal term will be a **differentiable distance metric**
against that prior, moderated by a tunable inertia parameter.

*Rationale:* a soft prior, not a hard constraint. Forcing structural immutability between
slices would prevent detection of field emergence and dissolution — the substantive
phenomenon of interest. The prior models institutional memory, so that observed shifts in
the field are data-driven rather than artifacts of stochastic initialisation. This matches
the treatment of every other constraint in this pipeline (soft penalties, never projections).

**Alignment caveat — resolve before implementing.** Community *k* in T1 and community *k* in
T2 are not the same community unless explicitly matched. A temporal penalty computed against
an unaligned `U_prior` would penalise arbitrary label permutations rather than genuine
structural drift, producing a meaningless inertia signal. Module 4 Section 5 already
contains Hungarian alignment (`scipy.optimize.linear_sum_assignment` over JSD and cosine
cost matrices); reuse that machinery to align T1 → T2 before computing any temporal
distance.

**Presence masks are already in place for this.** `build_presence_masks()` (§11, ticket 60)
identifies live-vs-padded entities per slice; any T1↔T2 alignment or comparison must restrict
to entities live in *both* slices, not just live in one.

### Model-quality evaluation for the main (22k-article) corpus

Currently the only model-quality signals are `math_loss` (reconstruction fit) and the three
`sociological_penalty` terms (`collapse_pen`, `coherence_pen`, `semantic_pen` — reality
checks the model is penalised against, Module 3). Both are already in use; neither tests
whether the discovered structure *generalises* or is *repeatable* across runs, which are
different questions from "does it fit" or "does it pass the reality checks." Proposed for
the full corpus, not the toy corpus — diagnostic-only, no production wiring implied by
listing it here:

1. **Held-out link prediction / cross-validation.** Mask a subset of observed (nonzero)
   entries per relation, fit on the rest, evaluate reconstruction on what was held out.
   Standard in the matrix-factorisation/recommender-systems literature; the only measure of
   the three considered that tests generalisation rather than in-sample fit. **Caveat to
   resolve before implementing, not after:** naive uniform-fraction masking is unsafe on
   sparse relations — `M_Parent_Art`'s 63 non-zeros (T1, §11) is the concrete toy-corpus
   example of a relation too sparse to mask without risking destabilising the fit entirely.
   Masking design must be relation-aware (skip or use a much smaller fraction on sparse
   relations) rather than a blanket k-fold. Re-check relation-level sparsity at 22k-article
   scale before fixing a masking fraction — density may differ substantially from the toy
   corpus's.

2. **Stability / consensus across seeds (cophenetic correlation or a simpler pairwise
   co-membership agreement).** Standard in the NMF-for-clustering literature (Brunet et al.
   2004 popularised cophenetic correlation specifically for NMF rank/K selection) — refit the
   same (config, K) cell across multiple seeds and measure how consistently entities get
   assigned to the same community, rather than how well any single fit reconstructs the data.
   Tests a different question than either loss or the reality checks: whether the *same*
   structure is found repeatably, not just a well-fitting one. Directly buildable with
   existing diagnostic tooling (`fit_or_load(..., seed=...)` already supports this) — no new
   fitting machinery required, only the consensus/agreement computation on top of it. This is
   also the belated implementation of "Test c: co-membership consensus," named early in this
   project's Problem-2 diagnostic agenda and never built.

**Considered and rejected: an R²/explained-variance analog.** Since every relation is already
Frobenius-normalised to `‖X‖²=1` (§4.2), a per-relation "fraction of variance explained"
number is almost free to compute (`relation_recon`, already computed per-relation inside
`run_inner_solver` before being summed into pooled `math_loss` — not currently exposed
per-relation, but derivable diagnostically without touching production). Rejected as a
*model-quality* metric (as opposed to a harmless relabelling) for three reasons: (a) no
K-adjustment — raw reconstruction loss decreases monotonically with K "for capacity reasons
alone" (§4.6), which is exactly why K-comparison already goes through hypervolume rather than
raw loss; an R² number would silently reintroduce that trap if ever used across K without the
same guard. (b) No calibrated baseline exists for what residual level counts as "good" on
sparse (~98% zero) binary relational data under a non-negative rank-K constraint — importing
continuous-regression R² intuitions (0.3 "decent," 0.7 "strong") would likely misread a
reasonable low-rank fit as a poor one. (c) It adds no information beyond what `math_loss`
already provides — it is a rescaling, not a new signal, unlike (1) and (2) above.

**Status: proposal only, not scheduled, not built.** No code exists for either (1) or (2).
Revisit when model-quality evaluation for the 22k-article run is actually being planned.

### Evaluation tools to consider borrowing from Tang et al. 2025 (added 2026-09-24)

Source: Tang, Wang, Zhao & Wang (2025), "Detecting memberships in multiplex networks via
nonnegative matrix factorization and tensor decomposition", *New J. Phys.* 27, 013007
(open access, DOI `10.1088/1367-2630/ada573`). Reviewed against this pipeline 2026-09-24;
their model (shared mixed memberships Θ + per-layer link matrices B⁽ˡ⁾) is structurally close
to ours (shared `U` per facet + per-relation `Z_r`), but their data is multiplex (one node
set, square binary layers), so most of their *fitting* techniques do not transfer. These
three *evaluation* pieces do:

1. **ℓ2,∞ membership error — consider adopting.** After optimally matching estimated to true
   communities (permutation), the largest row-wise Euclidean error between estimated and true
   membership vectors: `max_i ‖Θ_i − Θ̂_i Q‖`. Measures soft-membership recovery directly —
   the gap §4.18 E3 already flags ("the argmax-based recovery metric is crude against a soft
   partition"). Use in planted-structure tests. **Report alongside a mean row error**, since
   with 44–45% of live entities at degree 1 the maximum will be dominated by them.
2. **Matched cosine similarity between membership matrices — consider adopting.** Match
   communities between two solutions, then average per-community cosine similarity of the
   membership columns. Directly usable for (2) above (seed-stability/consensus) and for
   comparing toy vs. 22k, or `chunk12` vs. `chunk12v2`, solutions.
3. **Dirichlet(α) mixed-membership synthetic generator — consider partially adopting.**
   Entity membership vectors drawn from Dirichlet(α); α controls how mixed entities are, giving
   planted tests a tunable overlap level that matches this model's soft partition. **Partial
   only:** their generator has no degree heterogeneity (they list this as a limitation), so
   combine its membership draw with the existing degree/weight-preserving planted generator
   (FINDINGS §25) rather than replacing it.

**Status: proposal only, not scheduled, not built.** Not adopted (considered and judged
unsuitable here): their first/second-order binarized proximity matrix — conflicts with
`S_Art_Auth`'s log-damping (ticket 63) by turning many-author articles into co-author cliques,
and discards relation weights.

**Initialization idea (not an evaluation tool — kept in this subsection for provenance) — SPA
(Successive Projection Algorithm, corner-finding) as an alternative to NNDSVD, article-hub-only.**
Discussed 2026-09-24: running SPA across all facets pooled together is **rejected** — there is
no single meaningful cross-type distance in this heterogeneous model (a word and a university
meet only through shared community profile, via multiple distinct relation-chains — e.g.
word→article→journal←authors→university vs. word→article→author→university — never through
one directly comparable geometric distance). The only form considered viable: run SPA on the
`art` facet alone (the one facet every relation already routes through), to pick the starting
communities' pure *articles*, then initialize every other facet as now, by propagation along
real ties — not by SPA. Even that is speculative and untested; on the toy corpus, T1's 25
articles for up to K=6 makes it barely testable, so this is realistically a 22k-scale question.
**Status: proposal only, not built, not scheduled.**

---

## 11. chunk12 Facts (upstream data generator)

Established from measurement chunk12.py directly (`tensor_data_staging/toy_large/chunk12.py`,
`build_temporal_metagraph()`), not from 13v9. Relevant because 13v9 must not "fix" any of
this — it is deliberate upstream behavior that 13v9's own design already assumes.

### Global-vs-slice-specific entity indexing

chunk12 builds T1 and T2 from **one corpus** with two disjoint article-year windows
(T1: 2019–2022, T2: 2023–2025). Per its own comment (chunk12.py:76-78):

> Persistent domains are GLOBAL; Transient domain (art) is SLICE-SPECIFIC

Concretely: `get_idx(domain, key)` assigns permanent global integer IDs shared across both
slices for `auth`, `affil`, `journ`, `parent_he`, `core_child_he`, `core_atom`, `cousin_he`,
`fringe_atom`. `get_art_idx(art_id, is_t1)` assigns slice-local sequential IDs separately for
T1 and T2 articles. This means every non-`art` facet has **identical dimensions** across T1
and T2 — this is deliberate and is what will make T1↔T2 community comparison possible later
(§10). **Do not "fix" this to give each slice its own compact indexing** — that would break
the entire premise of the planned temporal extension.

**Consequence:** an entity (author, hyperedge, etc.) that only appears in T2 still occupies a
row/column in T1's matrices, filled with zeros — and vice versa. See live-entity fractions
below; this is severe (as low as 39% live in T1). Ticket 60 (`build_presence_masks`) exists
because of this.

### No `'dimensions'` key in the pickles

`compile_slice()` (chunk12.py:322-343) returns a plain `dict[relation_key -> scipy_sparse]`
with no `'dimensions'` entry, and neither pickle-dump call (chunk12.py:366, 370) adds one
after the fact. **[SUPERSEDED — line numbers drifted, 2026-09-23]:** the ticket 84 D4 `REPO_JOURNAL_IDS`/`known_repository_sources.json` refactor (§4.23) inserted ~33 new lines into `chunk12.py` above this point in the file. As of this correction, `compile_slice()` is at chunk12.py:355-376 and the two matrix-payload `pickle.dump()` calls are at chunk12.py:405 and 409. The described behavior (no `'dimensions'` key is ever written to the payload) is unchanged and re-verified directly against the current file -- only the cited line numbers moved. **Module 1's auto-discovery branch in `load_and_validate_data` is the live
code path on every run, not a fallback** — see §4.10. Do not add logic that assumes a
`'dimensions'` key might be present in the payload.

### Measured non-zero counts (both slices)

Via direct inspection of `Star_extended_matrices_t1.pkl` / `_t2.pkl`:

| Relation | T1 shape | T1 nnz | T2 shape | T2 nnz |
|---|---|---|---|---|
| `S_Art_Journ` | (25, 20) | **13** | (36, 20) | **13** |
| `S_Art_Auth` | (25, 461) | 218 | (36, 461) | 258 |
| `S_Auth_Affil` | (461, 66) | 95 | (461, 66) | 97 |
| `M_Atom_Child` | (642, 405) | 552 | (642, 405) | 898 |
| `M_Child_Parent` | (405, 160) | 211 | (405, 160) | 330 |
| `M_Fringe_Cousin` | (577, 435) | 481 | (577, 435) | 521 |
| `M_Cousin_Parent` | (435, 160) | 267 | (435, 160) | 304 |
| `M_Cousin_Child` | (435, 405) | 958 | (435, 405) | 1003 |
| `M_Parent_Art` | (160, 25) | **63** | (160, 36) | 98 |
| `M_Child_Art` | (405, 25) | 193 | (405, 36) | 313 |
| `M_Cousin_Art` | (435, 25) | 261 | (435, 36) | 301 |
| **TOTAL** | | **3,312** | | **4,136** |

(`auth`, `affil`, `journ`, and all semantic facets share the same dimension across T1/T2 as
documented above — only `art`'s dimension differs, 25 vs 36.)

**`S_Art_Journ`'s nnz was 24/35 as originally measured; it is 13/13 as of the ticket-84 D4
journal-repository-resolution fix** (dropping ties to arXiv/bioRxiv/ChemRxiv/Research
Square where no real venue could be resolved — see §4.21 — later corrected further, see
§4.23). `TOTAL` above is recomputed to match. `REPO_JOURNAL_IDS` (the set of source IDs this
drop applies to) is no longer a hardcoded literal in `chunk12.py`/`chunk12v2.py` — both now
load it from `toy_large/known_repository_sources.json` at runtime (§4.23).

### Measured live-entity fractions (union across active relations, ticket 60)

| Facet | T1 live / total | T1 % | T2 live / total | T2 % |
|---|---|---|---|---|
| `art` | 25/25 | 100.0% | 36/36 | 100.0% |
| `journ` | 14/20 | 70.0% | 12/20 | 60.0% |
| `affil` | 31/66 | 47.0% | 40/66 | 60.6% |
| `auth` | 212/461 | 46.0% | 253/461 | 54.9% |
| `core_atom` | 300/642 | 46.7% | 465/642 | 72.4% |
| `core_child_he` | 166/405 | 41.0% | 263/405 | 64.9% |
| `parent_he` | 63/160 | **39.4%** | 97/160 | 60.6% |
| `cousin_he` | 210/435 | 48.3% | 259/435 | 59.5% |
| `fringe_atom` | 307/577 | 53.2% | 388/577 | 67.2% |

T1 is consistently sparser (later time window, T2, has had more corpus growth) — every
non-`art` facet is 39–70% live in T1 vs 55–72% live in T2. This is the concrete magnitude
behind ticket 60's fix and CLAUDE.md's earlier claim ("at most 47% of authors and 39% of
parent hyperedges are live" in T1 — now measured exactly: 46.0% and 39.4% respectively). **[SUPERSEDED — 2026-09-23, re-verified directly against the production pickles]:** the `journ` row in the table above (14/20, 70.0% live in T1) is stale — it predates the ticket 84 D4 journal-repository-resolution fix (§4.23), which dropped `S_Art_Journ`'s T1 nnz from 24 to 13 and, with it, the number of distinct live journals. Recomputed directly from `Star_extended_matrices_t1.pkl`: **11/20 live journals in T1 (55.0%)**, not 14/20 — T2's figure (12/20, 60.0%) was already correct. This also revises the summary range above: T1's live fractions now span **39.4–55.0%** (`parent_he` to `journ`), not 39–70% — `journ` is no longer T1's maximum; `fringe_atom` (53.2%) is next highest.

### Mega-hub damping lives upstream, not in 13v9 (ticket 63)

chunk12's `build_log_damped_row_csr()` (chunk12.py:291-307) caps total row mass at
`log2(1 + degree)` instead of letting it scale linearly with degree, and is applied
specifically to `S_Art_Auth` (chunk12.py:328, `# [!] UPDATED: Apply logarithmic dampening to
Article-Author ties`) **[SUPERSEDED — line numbers drifted, 2026-09-23]:** same ~33-line shift as §11's "No `'dimensions'` key" note above (ticket 84 D4's `REPO_JOURNAL_IDS` refactor, §4.23). `build_log_damped_row_csr()` is now at chunk12.py:324-340; the `S_Art_Auth` call site and its `# [!] UPDATED` comment are now at chunk12.py:360-361. The formula and its S_Art_Auth-only application are unchanged and re-verified directly against the current file and the live production pickles -- only the cited line numbers are stale. — the article→author tie matrix. `S_Auth_Affil` instead uses plain
row-stochastic normalization (`build_row_stochastic_csr`); grammar relations
(`M_Atom_Child` etc.) are unweighted binary. **13v9 must not reimplement hub damping** —
the article-author weights it receives are already log-damped by the time they reach
`load_and_validate_data`.

**Update (ticket 84, §8):** `chunk12v2.py` now exists alongside `chunk12.py` (untouched),
extending this same damping to `M_Atom_Child`/`M_Fringe_Cousin`/`M_Cousin_Child`. Its output
(`Star_extended_matrices_t1_v2.pkl`/`_t2_v2.pkl`) has **identical shape and nnz** to the
table above — damping only reweights existing ties, never adds/removes one — registered
additively as `SLICE_PATHS['T1_v2'/'T2_v2']`, not the default `'T1'`/`'T2'`.
