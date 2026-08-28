# Phase 3A G07 Knockout Tournament Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Execute a preregistered knockout audit of G07-I01, I02, I03, I04, and I06 and advance at most three gate-eligible ideas without entering Phase 3B.

**Architecture:** Freeze immutable gates before observation, then run four focused analytic probes with exact computation only where a finite reduction is proved. Apply fatal gates before scores, synchronize all research-state files, and finish with digest and consistency checks.

**Tech Stack:** Markdown research records, PowerShell SHA-256/read-only validation, primary-source web literature search, BibTeX; optional Python rational arithmetic and pytest only if an enumerator passes the necessity gate.

## Global Constraints

- Use the frozen G07 baseline without policy completeness, all-action coverage, generative access, a known optimal policy, exact `Q*` realizability, or stronger model assumptions.
- Freeze `ROUND1_PROTOCOL.md`, `G07_DEPENDENCY_GRAPH.md`, and all candidate `KILL` / `DEMOTE / ADVANCE` conditions before any probe, new search, or enumerator.
- Log SHA-256, freeze time with timezone, and `FROZEN BEFORE OBSERVATION` in `DECISION_LOG.md`; later rule changes are append-only amendments and cannot retroactively rescue an idea.
- Label evidence as exact symbolic, certified rational bound, floating-point estimate, or search non-result.
- Never call a grid search exact; prove a finite vertex, policy, or piecewise-linear-cell reduction before exact enumeration.
- If code is needed, tests for known feasible, known violating, rational-versus-float, and residual output precede implementation.
- Solver failure, timeout, and numerical instability are tool failures, not mathematical infeasibility.
- Fatal gates precede scoring; at most three ideas advance and zero is allowed.
- I06 theorem drift is prohibited: failure of the geometric-mean formula kills G07-I06 under its original ID.
- Do not enter Phase 3B, begin a complete proof, run experiments, or draft a paper.
- This workspace has no Git repository; use SHA-256 and timestamps instead of commits.
- `PROJECT_STATE.md` must be the last file modified.

---

## File Map

- `ideas/tournament/ROUND1_PROTOCOL.md`: immutable gate definitions and evidence rules.
- `ideas/tournament/G07_DEPENDENCY_GRAPH.md`: immutable logical dependencies, conflicts, and dominance relations.
- `ideas/tournament/probes/I01_I02_SHARED_FEASIBILITY.md`: three-family exact-fork audit with residual certificates.
- `ideas/tournament/probes/I03_MARGIN_AUDIT.md`: theorem collision and logical fatal-gate audit.
- `ideas/tournament/probes/I04_TRANSVERSALITY_AUDIT.md`: five-class `kappa_*(r)` audit and covariance-scale stress tests.
- `ideas/tournament/probes/I06_INTERPOLATION_AUDIT.md`: geometric-mean theorem attack and theorem-drift record.
- `ideas/tournament/ROUND1_RESULTS.md`: terminal statuses, gate evidence, eligible scores, and finalists.
- `validation/sanity_checks/g07_tournament/README.md`: exactness policy and explanation of whether code was justified.
- `validation/sanity_checks/g07_tournament/exact_fork/`: optional tests and implementation only after a written necessity/finiteness decision.
- `validation/sanity_checks/g07_tournament/outputs/`: optional certified outputs with evidence labels.
- `ideas/IDEA_POOL.md`, `ideas/IDEA_RANKING.md`, `ideas/KILLED_IDEAS.md`: synchronized idea lifecycle.
- `literature/SOURCE_LEDGER.md`, `literature/references.bib`: targeted search and verified sources.
- `DECISION_LOG.md`: freeze record, decisions, and append-only amendments.
- `PROJECT_STATE.md`: final phase status; updated last.

### Task 1: Freeze the Protocol and Dependency Graph

**Files:**
- Create: `ideas/tournament/ROUND1_PROTOCOL.md`
- Create: `ideas/tournament/G07_DEPENDENCY_GRAPH.md`

**Interfaces:**
- Consumes: frozen baseline, five Idea Cards, consistency/distinctness/acceptance audits, proof-dependency and theorem-equivalence audits.
- Produces: immutable status gates referenced verbatim by all probes and results.

- [ ] **Step 1: Create the required directories without creating probe outputs**

  Use PowerShell `New-Item -ItemType Directory -Force` only for
  `ideas/tournament/probes`, `validation/sanity_checks/g07_tournament/exact_fork`,
  and `validation/sanity_checks/g07_tournament/outputs`.

- [ ] **Step 2: Write the protocol before observing results**

  For each of I01, I02, I03, I04, and I06, write: theorem identity; decisive
  falsification target; cheapest valid probe; what the probe proves; what it
  cannot prove; exact `KILL`, `DEMOTE / PARK`, and `ADVANCE TO FINAL TOURNAMENT`
  conditions; reverse evidence; fatal-gate ordering; scoring eligibility. Include
  the four evidence labels and the no-pseudo-exactness rules.

- [ ] **Step 3: Write the dependency graph before observing results**

  Record the I01/I02 opposite fork; I06's dependence on I01 at `Delta=0`; the
  contradiction between an I02 exact lower and I06's current endpoint; I03/I04
  coexistence but changing paper value; shared-probe updates; and dominance
  relations. Explicitly state that I01 and I02 remain distinct research programs.

- [ ] **Step 4: Run a preregistration completeness check**

  Run a read-only search confirming all five IDs and all three statuses occur in
  `ROUND1_PROTOCOL.md`, and all dependency relations occur in
  `G07_DEPENDENCY_GRAPH.md`. Expected: no missing ID, status, or required edge.

### Task 2: Record and Verify the Freeze

**Files:**
- Modify: `DECISION_LOG.md`

**Interfaces:**
- Consumes: the two Task 1 files.
- Produces: authoritative digests and time after which observation is allowed.

- [ ] **Step 1: Compute SHA-256 and a timezone-aware freeze time**

  Run `Get-FileHash -Algorithm SHA256` on both files and obtain
  `Get-Date -Format o`. Do not run probe, search, or enumeration commands first.

- [ ] **Step 2: Append the freeze record**

  Append a Phase 3A freeze entry containing both absolute project-relative paths,
  uppercase hashes, the single freeze time, and status
  `FROZEN BEFORE OBSERVATION`. State that no Phase 3A probe output or new search
  result had been observed.

- [ ] **Step 3: Recompute hashes**

  Expected: both recomputed hashes exactly match the decision-log entry. From
  this point forward, do not modify either frozen file unless an append-only
  amendment is unavoidable.

### Task 3: Audit the I01/I02 Exact Fork

**Files:**
- Create: `ideas/tournament/probes/I01_I02_SHARED_FEASIBILITY.md`
- Create: `validation/sanity_checks/g07_tournament/README.md`
- Optionally create after the code-necessity gate only:
  `validation/sanity_checks/g07_tournament/exact_fork/test_exact_fork.py`
- Optionally create after tests fail:
  `validation/sanity_checks/g07_tournament/exact_fork/exact_fork.py`
- Optionally create:
  `validation/sanity_checks/g07_tournament/outputs/exact_fork_certificates.json`

**Interfaces:**
- Consumes: frozen residual fields and I01/I02 gates.
- Produces: per-family constraint certificates and separate I01/I02 status evidence.

- [ ] **Step 1: Define analytic residual conventions**

  Specify signs and zero conditions for optimality, coverage, uniform IBE,
  observational distance, and common-policy value separation. State dimension,
  horizon, and action counts. Define covariance pseudoinverse/range conventions.

- [ ] **Step 2: Audit paired latent-state cancellation**

  Give the finite MDP/data family algebra, compute every residual independently,
  and identify the first broken constraint. Label each computation by evidence
  tier; do not infer feasibility from a failed search.

- [ ] **Step 3: Audit initial-branch mixture cancellation**

  Repeat the full residual table and first-broken-constraint analysis for the
  context/mixture family.

- [ ] **Step 4: Audit stagewise cancellation**

  Repeat the full residual table and first-broken-constraint analysis for the
  stagewise family.

- [ ] **Step 5: Decide whether an enumerator is necessary and exact**

  Write the decision in the validation README. Code is permitted only if a
  preregistered gate remains undecided and a finite reduction is proved. The
  proof must identify deterministic policies, vertices, or cells and explain
  why checking them is sufficient.

- [ ] **Step 6: If and only if Step 5 permits code, write tests first**

  The test module must contain four named tests:
  `test_known_feasible_instance`, `test_known_constraint_violation`,
  `test_rational_float_consistency`, and `test_residual_schema`. Run them before
  implementation; expected result is failure because `exact_fork.py` is absent
  or its interface is unimplemented.

- [ ] **Step 7: If tests were required, implement only the proved finite audit**

  Implement exact rational residual evaluation and emit fields
  `optimality_residual`, `coverage_residual`, `ibe_residual`,
  `observational_distance_residual`, `value_separation_residual`, `dimension`,
  `horizon`, and `actions`. Run all four tests; expected: pass. Any solver or
  timeout outcome is recorded as a tool failure.

- [ ] **Step 8: Apply I01 and I02 gates separately**

  Use `COUNTEREXAMPLE CANDIDATE REQUIRING PROOF AUDIT` only if every constraint
  has an independent certificate. A search non-result may demote or leave I01
  open according to the frozen gate, never prove it.

### Task 4: Run the I03 Margin Fatal-Gate Audit

**Files:**
- Create: `ideas/tournament/probes/I03_MARGIN_AUDIT.md`
- Modify if new verified sources are found: `literature/SOURCE_LEDGER.md`
- Modify if new verified sources are found: `literature/references.bib`

**Interfaces:**
- Consumes: frozen I03 gates and primary theorem sources.
- Produces: first fatal gate or a complete minimal-survival case; no program.

- [ ] **Step 1: Derive the claimed exponent exactly**

  Optimize `epsilon/sigma + K sigma^(alpha+1)` symbolically and record whether
  the exponent itself adds content beyond this one-dimensional balance.

- [ ] **Step 2: Check the anchor-proof order of operations**

  Determine whether margin localization is available before the mean-feature
  coverage bottleneck. Identify the exact unavailable measurable quantity if it
  is not.

- [ ] **Step 3: Perform targeted primary-source collision search**

  Verify theorem statements and assumptions for Hu–Kallus–Uehara,
  Chen–Jiang, Wang–Cui–Du, Liu–Snyder–Wei, and the nearest forward/backward
  margin neighbors. Log queries and theorem-level comparisons; add only sources
  with verified author/title/year/venue-or-identifier fields.

- [ ] **Step 4: Apply gates in frozen order and stop at the first fatal one**

  Check H=1 plug-in behavior, unknown-optimal-occupancy observability,
  uniform-gap endpoints, and minimal matching-lower feasibility only until a
  fatal gate is established. Record unrun later work as stopped by protocol.

### Task 5: Run the I04 Transversality Audit

**Files:**
- Create: `ideas/tournament/probes/I04_TRANSVERSALITY_AUDIT.md`
- Modify if new verified sources are found: `literature/SOURCE_LEDGER.md`
- Modify if new verified sources are found: `literature/references.bib`

**Interfaces:**
- Consumes: frozen `kappa_*(r)` definition and I04 gates.
- Produces: five explicit classes and sufficiency/necessity/collision verdicts.

- [ ] **Step 1: State a finite-reduction rule for each class**

  For finite-horizon finite-action examples, show that occupancy sets are convex
  hulls of finitely many deterministic-policy occupancy vectors and state why
  the relevant distance or linear functional reduces to vertices or finitely
  described faces. If a nonlinear ratio remains, report one-sided bounds rather
  than an exact optimum.

- [ ] **Step 2: Compute five classes with evidence labels**

  Cover full local coverage, anchor-lower-like geometry, mean cancellation, flat
  optimal face/ties, and positive transversality with incomplete or rescaled
  covariance. Separate data span from covariance eigenvalue scale in every
  table.

- [ ] **Step 3: Compare neighboring notions**

  Compare the definition with anchor mean coverage, feature covariance, density
  ratios, metric regularity/error bounds, and Neu–Okolo occupancy geometry using
  theorem-level primary sources.

- [ ] **Step 4: Apply fatal tests**

  Test whether I04 is a rename of standard coverage, assumes an inaccessible
  occupancy body, provides a free oracle, permits positive `kappa` with
  square-root hardness, permits zero `kappa` with linear-easy behavior, or
  ignores covariance scale. Stop investment after the first established fatal
  gate while preserving the five-class audit required by the protocol.

### Task 6: Attack I06 Without Theorem Drift

**Files:**
- Create: `ideas/tournament/probes/I06_INTERPOLATION_AUDIT.md`

**Interfaces:**
- Consumes: frozen I06 formula, I01/I02 dependency, and I06 gates.
- Produces: status of the exact geometric-mean theorem under the original ID.

- [ ] **Step 1: Audit endpoint and scaling identities**

  Check `Delta=0`, `Delta` much smaller than `epsilon_BE`, and fixed positive
  `Delta`; distinguish identities obtained by algebra from conjectured behavior.

- [ ] **Step 2: Try three explicit stress mechanisms**

  Analyze reward scaling, rare-branch embedding, and mixture constructions,
  tracking how `epsilon_BE`, `Delta`, coverage, observational equivalence, and
  regret co-scale. Reject any mechanism that strengthens the frozen baseline.

- [ ] **Step 3: Check quantifier and information coherence**

  Determine whether a scalar global `Delta` controls the local ambiguity,
  whether the theorem is uniform over all comparators with the same `Delta` and
  coverage, and whether the learner knows `Delta`.

- [ ] **Step 4: Apply I06 gates under the same ID**

  If the current formula fails, record G07-I06 as killed. Mention a possible
  discontinuity only as reverse evidence requiring a new future ID; do not add
  it to this round's pool or finalist list.

### Task 7: Consolidate Evidence and Apply Fatal Gates

**Files:**
- Create: `ideas/tournament/ROUND1_RESULTS.md`

**Interfaces:**
- Consumes: four probe files, frozen protocol, dependency graph, verified sources.
- Produces: exactly one terminal status per input and an eligible-only score table.

- [ ] **Step 1: Cross-check dependency propagation**

  Propagate exact-fork evidence to I06 only as allowed by the frozen graph. Do not
  treat evidence for one branch as a proof of the other. Record how I03/I04's
  paper value changes without using that change as a fatal theorem gate.

- [ ] **Step 2: Assign one allowed terminal status per idea**

  Use only `KILL`, `DEMOTE / PARK`, or `ADVANCE TO FINAL TOURNAMENT`. Cite the
  exact frozen gate and the strongest evidence tier supporting it.

- [ ] **Step 3: Score only fatal-gate survivors**

  Use the Phase 3A scoring dimensions from the prompt. Exclude killed ideas from
  numeric comparison. Do not let significance scores compensate for theorem,
  collision, or assumption failure.

- [ ] **Step 4: Select zero to three finalists**

  Include only ideas whose status is `ADVANCE TO FINAL TOURNAMENT`; list remaining
  decisive unknowns and explicitly state that no champion has been selected.

### Task 8: Synchronize Idea and Literature Records

**Files:**
- Modify: `ideas/IDEA_POOL.md`
- Modify: `ideas/IDEA_RANKING.md`
- Modify: `ideas/KILLED_IDEAS.md`
- Modify: `literature/SOURCE_LEDGER.md`
- Modify: `literature/references.bib`
- Modify: `DECISION_LOG.md`

**Interfaces:**
- Consumes: terminal statuses and source verification.
- Produces: consistent project records before final state update.

- [ ] **Step 1: Update the idea pool and ranking**

  Preserve original IDs and theorem identities. Mark killed, parked, and advanced
  statuses consistently; the ranking file must identify Phase 3A gate eligibility
  rather than a champion.

- [ ] **Step 2: Append killed ideas**

  For every `KILL`, append the failed frozen gate, decisive evidence, first broken
  assumption or theorem component, reverse evidence, and whether a future new ID
  would be required.

- [ ] **Step 3: Validate bibliography fields**

  For every newly added entry, cross-check authors, title, year, venue or arXiv
  identifier, and DOI when present against at least two authoritative metadata
  sources when available. Record discrepancies and do not silently normalize
  uncertain fields.

- [ ] **Step 4: Append the Phase 3A decision record**

  Record all five statuses, finalist count, code/no-code decision, amendment
  status, and the fact that Phase 3B, proof completion, experiments, and paper
  writing were not started.

### Task 9: Update Project State Last

**Files:**
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: completed results and synchronized records.
- Produces: authoritative next-step state.

- [ ] **Step 1: Verify all other required files exist and are final**

  Check the two frozen files, four probes, round results, validation README,
  three idea records, two literature records, and decision log. Do not edit any
  of them after proceeding.

- [ ] **Step 2: Update `PROJECT_STATE.md`**

  Record Phase 3A completion, all terminal statuses, finalists, decisive unknowns,
  and explicit prohibitions on Phase 3B/proof/paper work. Make this the final
  filesystem write.

### Task 10: Read-Only Verification Before Completion

**Files:**
- Verify only; no writes.

**Interfaces:**
- Consumes: all Phase 3A outputs.
- Produces: completion evidence for the final response.

- [ ] **Step 1: Verify frozen digests**

  Recompute both SHA-256 values and compare them character-for-character with
  `DECISION_LOG.md`. Expected: two matches and no amendment unless explicitly
  logged.

- [ ] **Step 2: Verify terminal-status cardinality**

  Check that each of I01, I02, I03, I04, and I06 has exactly one status in the
  canonical status table, killed IDs appear in `KILLED_IDEAS.md`, and finalist
  count is between zero and three.

- [ ] **Step 3: Verify forbidden-work boundaries and evidence labels**

  Search for unsupported uses of `exact`, missing residual fields, theorem drift,
  or claims of Phase 3B/proof completion/experiments/paper drafting. Resolve any
  problem before the project-state write; after Task 9, report a failure rather
  than mutate state silently.

- [ ] **Step 4: Verify final-write ordering**

  Compare required file modification times. Expected: `PROJECT_STATE.md` is the
  latest required mutable state file. Capture counts and hashes in the final
  response without modifying files.
