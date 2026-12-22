# Diagonal core matrices: what we know, what we do not know, what could be done — with a note on (normalised) purity

Study 1A, Psychology data set (2,136 articles), K = 4 communities, approach 1, reported fit: seed 97 (stage 4).
Research-level briefing (2026-12-22, RUN_LOG RL-742), assembled from the records cited in brackets. "In general" means what holds for this kind of model whatever the data (mathematics, literature, test data generated with known structure, called *planted worlds*). "In our data" means the Psychology data set and our fits. Most diagnostics come from the earlier stage-2 K = 4 fits and from planted worlds built from them; the reported fit confirms the diagonal cores.

## Part 0. What a core matrix says

- The model reconstructs each relational matrix (parent×child, child×article, author×article, author×organisation, article×journal) from the two facets' loadings and one **core matrix** of size 4 × 4 per relational matrix (together: the core tensor Z).
- A **diagonal cell (k, k)** says how strongly entities that share community k are tied in this relation.
- An **off-diagonal cell (k, l)**, called a **community link**, would say that entities of community k are systematically tied to entities of community l (for example, authors whose membership lies in c0 tend to write articles whose membership lies in c3).
- **In the reported fit every off-diagonal cell is at the floor (10⁻⁷), in all five matrices.** The model therefore describes every relation as within-community, and a tie between communities can arise only through **mixed memberships**: entities whose membership is split over several communities.

## Part 1. What we know

### 1A. In general

1. **A community link and mixed memberships can stand in for each other.** The same ties can be described by a link between two communities or by entities with mixed memberships (decided term: *rotational ambiguity between the core and the factor matrices*; GLOSSARY 26).
2. **Facets that occur in only one relational matrix: the two descriptions are exactly interchangeable.** This is a known result (Saha, Barbarino & Gillis 2025, arXiv) and was confirmed in planted worlds: links there were never recovered (0 % at every link strength; RL-503).
   - In approach 1 this concerns **parents, organisations and journals**.
   - For them a diagonal core says nothing about whether links exist, and their mixed memberships may be links in disguise.
   - This is an **identification limit**: more seeds or fits cannot resolve it.
3. **Facets in several relational matrices: exact substitution is ruled out under conditions.** Two of the project's own results, checked with the proof assistant Lean (`plans/ticket107_layer2/identifiability_results.md`, R5, R6, R10):
   - a link cannot be re-expressed exactly as mixing (R5, R6);
   - mixing cannot be re-expressed exactly as a spurious link (R10).

   Both require every community to have at least one *pure entity* (membership entirely in that community) in the facets involved, and the other matrices to be within-community. They concern exact equality only; real fits are approximate.
4. **The substitution runs more easily in one direction.** Turning a link into mixing is always arithmetically possible; turning mixing into a link needs negative values unless memberships can be un-mixed (R9, R10). The model therefore errs towards "mixing", not towards invented links.
5. **Planted worlds: the method is conservative.** It rarely invents links: a *false between-community link* (GLOSSARY 27) appeared 0 % of the time apart from two special cases (RL-503). It often misses real ones:
   - **Approach 1, author×article:** a link holding 23 % of the tie value was absorbed into memberships in 10 of 10 worlds, and it made authors look mixed: 44 % of truly unmixed authors received a share of at least 10 % in the partner community, against 22 % without the link (RL-535).
   - **Child×article:** links were only partly kept in the core (39–42 % of their size), and only thanks to the child similarity term in the loss; without it 0 %, and communities were lost (RL-503).
   - **Article×article (approach 2):** recovered only when the link is strong (RL-503).

### 1B. In our data

1. **The cores are diagonal in every fit**, including the reported fit (reconstruction check, Part 1.5; RL-275, RL-503, RL-513).
2. **This is not imposed by the loss.** No term pushes cores towards diagonal; off-diagonal cells are free above the floor. Evidence that the loss surface itself favours a diagonal core at K = 4 (RL-512, RL-513):
   - links given at the start (50 % of the diagonal) all closed during fitting;
   - forcing the cores to be diagonal changed the loss negligibly (+0.4, against a seed-to-seed median of 1.0);
   - raising any single off-diagonal cell would increase the loss;
   - random starts that kept links ended clearly worse (+25 / +35 on a loss of about 1,600) and predicted held-out ties worse.

   This shows a local optimum, not a proven global one.
3. **Visible consequences in our results:**
   - tie value between communities comes only from mixed entities;
   - the model cannot express "authors holding c0 shares write articles holding c3 shares" without side effects. This is the mechanism ("a loading is not selective") behind the largest author×article misfit ([reconstruction check](../within_between_community_ties/tie_alignment.md), Part 5).
4. **No community link is established anywhere.** The *seesaw measurement* looks for the trace an absorbed link would leave: for the same community pair, one relational matrix under-reconstructed and another over-reconstructed (GLOSSARY 36–39). Results (stage 2; RL-504, RL-583):
   - child×article shows no trace;
   - an article×article candidate (approach 2) stopped standing out against no-link worlds closer to the real data;
   - approach 1 shows a small author×article → author×organisation signal.

   By decision, absence of links is never claimed; only a detection limit is stated (RL-551).
5. **For single-relation facets the data rarely rule a link out** (stage 2, RL-504). The share of their between-community tie value compatible with a link is 81–100 % for parents and journals and about 50 % for organisations in approach 1.

## Part 2. What we do not know but should

**Table 1. Open questions about the diagonal cores.** *Open question*: what is unknown. *Why it matters*: what depends on the answer. *What blocks it*: why it cannot yet be answered.

| Open question | Why it matters | What blocks it |
|---|---|---|
| Do real community links exist, and where? | How much of the mixedness is genuine (an article that really combines two topics) and how much is absorbed links (c0 authors systematically writing c3 articles)? This affects the certainty of membership shares and how ties between communities are interpreted in the interaction blocks. | Inadequate no-link worlds (next row). |
| A fair reference: what would real-like data without links look like? | The existence test compares the real seesaw against worlds without links. | **No-link world generation.** Model-generated worlds (W0) are easier than the real data (two fits agree about 10 times more for articles), compress tie counts (articles with 6–20 ties get 2.4 times as many) and leave about 40 % of one-tie entities without ties (RL-568, RL-569). Degree-preserving worlds (W2) keep tie counts but destroy clustering (article×article transitivity 0.77 → 0.05) and the dependencies between matrices (co-authors sharing organisations; children sharing a parent also sharing an article 0.65 → 0.25), so a test against them could flag structure the worlds lack rather than a link (RL-597, RL-601, RL-603). The owner therefore held the existence test (RL-602). The *reshuffled byline world* (W3) has preliminary design approvals but is not built; a joint semantic generator is not designed. |
| How large is the effect on memberships in approximate fits? | It would size the possible inflation of mixedness. | **No theory.** All exact results are equalities; no bound on the size of the trace is known (the main open mathematical question). A bound would rest on untestable assumptions about the truth. |
| How uncertain are the membership shares of parents, organisations and journals? | Their shares are not identified; the range over fits measures only variation between fits, not this. | **Identification limit** with these data and this design. A range (the *admissible-link range*, GLOSSARY 12) can be reported; it was computed on stage-2 fits, not yet on the reported fit. |
| Do our facets meet the conditions of the uniqueness results (pure or near-pure entities for every community; sufficiently scattered memberships)? | Decides whether R5, R6 and R10 plausibly apply to the real data. | No check method settled (a near-pure entity count was proposed, not approved). |
| Is the diagonal solution the global optimum or a basin reached from our starts? | Decides whether "no links" is a property of the data or of the search. | Only local checks so far (gradient signs, structured and random starts). |

Planted calibration is mostly for approach 2. For approach 1 only the author-facet arm (author×article links, author and organisation bridges) has been calibrated (RL-535).

## Part 3. What could be investigated later (options, none decided)

1. **Build the reshuffled byline world (W3) and a joint semantic generator; then run the held existence test for approach 1.** Precondition for any statement about real links.
2. **Admissible-link range for the reported fit.** For parents, organisations and journals: how much of their between-community tie value is compatible with a link; report their membership shares with this caveat. Cheap, on saved fits.
3. **Near-pure entity count** per facet and community (needs approval): tells whether the identification results plausibly hold.
4. **A restoration instrument:** move the mixed share that the data do not support into the core, or penalise mixedness; calibrate in planted worlds first (proposed RL-538, not decided).
5. **Design changes that give links a chance:** external information for single-relation facets (for example a journal's own scope beyond the LLM-related articles), links fixed in advance from theory, other K. These are model changes, not checks.
6. **Not recommended now:** a mathematical bound for approximate fits (rests on untestable assumptions); a wider search for other optima (random starts so far always ended worse).

**Summary.** The model never shows community links, and the method makes that a weak statement. Where a facet sits in only one relation (parents, organisations, journals), links and mixed memberships cannot be told apart in principle. Elsewhere, planted tests show that links tend to be absorbed into mixed memberships rather than shown. Mixedness in our results may therefore partly be absorbed community links. Testing this needs no-link reference worlds that preserve the real data's clustering and dependencies between matrices, which do not yet exist.

## Part 4. Note: purity and normalised purity

**What they are for.** They answer one question: did two fits of the same model, started from different seeds, find the same community? They are not properties of the data or of single entities. They were used in the stage-4 *mode rule*, which decided whether the 100 seeds reached one solution or several; it gave the dominant mode of 95 seeds, whose medoid is the reported fit (seed 97). Records: RL-625 to RL-629; `plans/ticket107_layer2/normalised_purity_triangulation.md`.

**Naming clash.** A *pure entity* (Part 1A) is an entity whose whole membership lies in one community. It is unrelated to (normalised) purity, which compares two fits.

**The question at the research level.** Take community k in seed s and its matched community in seed t (matching is needed because community labels are arbitrary). Do the same entities hold their membership shares in it, or has the community been split, merged or replaced? A score below 0.5 marks a **forced match**: the matching had to pair communities that do not correspond. Two seeds count as the same solution only if no community in any facet (journals excluded) has a forced match.

**Raw purity (first version).** The smaller of two shares:
- *forward*: of community k's total membership share in seed s, the part that lies on the matched community in seed t (low after a split);
- *reverse*: the same from seed t's side (low after a merge).

With hard memberships this is |A ∩ B| / max(|A|, |B|), the overlap of the two member sets divided by the larger set (the Braun-Blanquet coefficient). A community of 20 entities split evenly in two gives 10 / 20 = 0.5, the boundary.

**Why raw purity failed with soft memberships.** A solution compared with an exact copy of itself scores below 1: the score equals the membership-weighted average share in k, so it shrinks the more mixed the entities are. Two articles with memberships (0.8, 0.2) and (0.2, 0.8) score (0.64 + 0.04) / (0.8 + 0.2) = 0.68 against their own copy. In our fits an identical copy would score about 0.70 for children and 0.85–0.91 for the other facets, so the fixed threshold 0.5 demanded different things of different facets.

**Normalised purity (decided, RL-629).** Each side's share is divided by what an identical copy would score, so identical solutions score 1 however mixed the memberships are. It simplifies to

$$\tilde\pi_k = \cos(p_{\cdot k}, q_{\cdot k}) \times \frac{\min\bigl(\lVert p_{\cdot k}\rVert, \lVert q_{\cdot k}\rVert\bigr)}{\max\bigl(\lVert p_{\cdot k}\rVert, \lVert q_{\cdot k}\rVert\bigr)}$$

- p_·k and q_·k: the columns of community k, i.e. every entity's membership share in k, in seeds s and t.
- First factor, **shape**: the cosine similarity of the two columns (Tucker's congruence): do the same entities hold large shares in k?
- Second factor, **size**: the ratio of the column lengths: does the community have a similar overall weight in both seeds?
- With hard memberships it equals raw purity.

**Worked example (invented numbers).** Community k's shares for four entities: seed s (0.8, 0.2, 0.6, 0), seed t (0.8, 0.2, 0, 0.6); entity 3 has left the community and entity 4 has joined.
- Raw purity: overlap 0.64 + 0.04 = 0.68, divided by the total share 1.6, gives 0.43 — below 0.5, so it would wrongly count as a forced match although two of three members stayed.
- Normalised purity: 0.68 divided by the squared column length 1.04 (equal in both seeds) gives 0.65 — the same community. Here the cosine is 0.65 and the length ratio 1.
- An identical copy: raw purity 1.04 / 1.6 = 0.65; normalised purity 1.00.

**What the checks showed (RL-628, RL-629).**
- Pairs of fits with entities shuffled gave at most 0.40 for any community, so 0.5 is conservative on these data.
- Simulated known changes: identical solutions score 1; a full merge of two communities is caught; moving half of one community's members to another sits at the boundary for sharp memberships and goes undetected for diffuse ones; halving a community's size alone scores exactly 0.5.
- In real pairs of fits the lowest score is set mainly by shape (cosine 0.61–0.72), not by size (length ratio 0.92–0.97); it usually falls on organisations.
- By decision the cosine and the length ratio are reported beside every score.
