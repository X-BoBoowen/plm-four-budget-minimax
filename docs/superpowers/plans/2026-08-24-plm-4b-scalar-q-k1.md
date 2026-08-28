# PLM-4B Scalar-q K1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Repair only S-002/RN-001 by certifying a fixed-`rho`, target-capped root-`n` scalar hard experiment and every all-`n` splice that consumes it.

**Architecture:** Preserve Candidate-C1-R1, Master-R3, K0, bibliographies, and AI returns byte-for-byte. Freeze six K1 control documents before new derivation, then use an exact-rational checker to reproduce the old failure and certify the capped raw law, likelihood distance, envelopes, and splice constants. Store mathematical certificates separately from governance and write `PROJECT_STATE.md` last.

**Tech Stack:** Markdown proof records; Python standard-library `fractions.Fraction` and `unittest`; PowerShell SHA-256/read-only verification.

**Spec:** PI phase specification `PLM-4B-SCALAR-Q-K1 — ROOT-n TARGET-SPACE AND ALL-n SPLICE AUDIT` supplied in the current task.

## Global Constraints

- Only S-002/RN-001 is active.
- The revised theorem field requires fixed `c_rad>0`, as accepted from K0.
- No Candidate, Master, bibliography, K0, AI-return, or prior proof-asset modification.
- Do not repair S-001/M-001, M-002, M-003, M-004, measurability/triangular-array presentation, or novelty/significance.
- Do not change any headline rate or redesign P/O/M.
- Formal progress remains 82%; no human-audit credit or external action.
- The repository has no authorized Git workflow; immutable SHA-256 checkpoints replace commits.

---

### Task 1: Authority intake and K1 freeze

**Files:**
- Create: `strategy/plm_4b_scalar_q_k1/K1_PROTOCOL.md`
- Create: `strategy/plm_4b_scalar_q_k1/FROZEN_SCALAR_EXPERIMENT.md`
- Create: `strategy/plm_4b_scalar_q_k1/TARGET_AND_ENVELOPE_OBLIGATIONS.md`
- Create: `strategy/plm_4b_scalar_q_k1/ALL_N_SPLICE_DEPENDENCY.md`
- Create: `strategy/plm_4b_scalar_q_k1/FATAL_GATES.md`
- Create: `strategy/plm_4b_scalar_q_k1/TERMINAL_RULES.md`
- Modify: `DECISION_LOG.md`

**Interfaces:**
- Consumes: K0 Terminal A and Candidate Appendix C.3 as immutable inputs.
- Produces: frozen domain, raw-law formulas, 30-field checklist, splice dependency map, and terminal gates.

- [ ] **Step 1: Verify authority and reproduce the source formula read-only**

Check K0 final/freeze hashes, Candidate/Master/bibliography anchors, and the exact source definitions `d_rho`, `delta_n`, four-atom law, Gram constant, and `c_q,rho`.

- [ ] **Step 2: Write all six controls before any capped derivation**

Freeze the candidate cap only as an object to test:

```text
d_rho^star candidate = min{3, B0/16, B0/(16 sqrt(v0))}
```

Do not assert it is valid in a frozen control.

- [ ] **Step 3: Hash the six controls and record observation state**

Record individual SHA-256 values and explicitly state that only the old counterexample and uncapped source law had been observed.

### Task 2: Exact regression tests for target cap and raw law

**Files:**
- Create: `validation/plm_4b_scalar_q_k1/test_scalar_q_exact.py`
- Create after RED: `validation/plm_4b_scalar_q_k1/scalar_q_exact.py`

**Interfaces:**
- Consumes: frozen scalar formulas.
- Produces: exact functions `old_scale`, `capped_scale`, `atom_law`, `one_sample_gram`, `product_distance_bound`, and `splice_constant`.

- [ ] **Step 1: Write a failing reproduction test**

```python
def test_old_scale_reproduces_B0_64_v0_1_n1_failure():
    self.assertEqual(old_scale(F(64), F(1)), F(4))
    self.assertEqual(abs(old_theta(F(64), F(1), 1)), F(4))
    self.assertGreater(abs(old_theta(F(64), F(1), 1)), F(3))
```

- [ ] **Step 2: Run and observe RED**

Run the standard-library unittest command. Expected failure: missing `scalar_q_exact` implementation.

- [ ] **Step 3: Implement only old-law reproduction and rerun GREEN**

Add the old scale/target functions and confirm the exact counterexample.

- [ ] **Step 4: Write failing cap/raw-law/boundary tests**

Use hand-derived rational fixtures for `B0=64,v0=1`; `B0=3`; small `v0`; near-saturation rational square `v0`; all three cap branches; `n=1,2,15,16`; target equality; atom/response/envelope margins; worst Gram/product-distance constant; and splice coefficients.

- [ ] **Step 5: Run and observe RED for missing capped functions**

Expected failure: missing capped-scale/raw-law interfaces.

- [ ] **Step 6: Implement minimal exact arithmetic and rerun all tests**

Use no floating point in proof assertions. Any square-root branch fixture must use a rational square so the scale is exact.

### Task 3: Thirty-field raw-law certificate

**Files:**
- Create: `theory/plm_4b_scalar_q_k1/SCALAR_RAW_LAW_CERTIFICATE.md`
- Create: `theory/plm_4b_scalar_q_k1/TARGET_AND_ENVELOPE_AUDIT.md`
- Create: `theory/plm_4b_scalar_q_k1/LIKELIHOOD_TV_TESTING_AUDIT.md`
- Create: `theory/plm_4b_scalar_q_k1/M1_COMPLEXITY_AUDIT.md`

**Interfaces:**
- Consumes: the exact capped formulas and passing rational fixtures.
- Produces: the required 30 independent fields and explicit positive `c_q,rho^star`.

- [ ] **Step 1: Derive the capped four-atom raw law from scratch**

Use `X` constant, singleton nuisances, `T=±sqrt(v0)`, `Y=(B0/2)R`, and the recomputed conditional Bernoulli masses.

- [ ] **Step 2: Prove target and every envelope without clipping the law**

Separate target membership `|beta|<=3` from estimator clipping and show strict/weak boundary cases explicitly.

- [ ] **Step 3: Recompute likelihood, one-sample Gram, product distance, TV, and expected-L1 testing**

Do not inherit a displayed constant without substitution of `d_rho^star`.

- [ ] **Step 4: Certify singleton M1 and zero positive-radius complexity**

Leave zero-radius syntax untouched and cite it only as the inactive S-001/M-001 issue.

- [ ] **Step 5: Complete all 30 required rows**

Each row states the object, required inequality, exact derivation, and boundary disposition.

### Task 4: All-`n` splice and hostile audit

**Files:**
- Create: `theory/plm_4b_scalar_q_k1/ALL_N_SPLICE_CERTIFICATE.md`
- Create: `theory/plm_4b_scalar_q_k1/BOUNDARY_FALSIFIER_AUDIT.md`
- Create: `theory/plm_4b_scalar_q_k1/PROOF_AUDIT.md`
- Create: `review/PLM_4B_SCALAR_Q_K1_RED_TEAM.md`

**Interfaces:**
- Consumes: `risk>=c_q,rho^star q` with fixed positive constant.
- Produces: P/O/M/ab/max-to-sum/zero/equality dependency closure and the strongest surviving objection.

- [ ] **Step 1: Recompute each splice coefficient**

Record exact losses for P, O, M, and `ab`, and prove they use only fixed `rho`.

- [ ] **Step 2: Run all required falsifier cells**

Use exact rational values or certified analytic intervals for unbounded/limit regimes.

- [ ] **Step 3: Independently rederive from raw law and attack all assumptions**

Specifically test target range, response envelope, likelihood distance, and splice constants in that order.

- [ ] **Step 4: Write the internal Reviewer-2 report**

Keep AI/human classification explicit and do not adjudicate inactive issues.

### Task 5: Terminal, state, and immutable verification

**Files:**
- Create: `theory/plm_4b_scalar_q_k1/FINAL_DECISION.md`
- Create: `audit/plm_4b_scalar_q_k1/PROTECTED_BASELINE.md`
- Create: `audit/plm_4b_scalar_q_k1/ARTIFACT_HASH_MANIFEST.md`
- Modify: `DECISION_LOG.md`
- Modify last: `PROJECT_STATE.md`

**Interfaces:**
- Consumes: every K1 certificate, exact test output, and protected baselines.
- Produces: exactly one legal K1 terminal and a read-only final state.

- [ ] **Step 1: Select one terminal from frozen gates**

Terminal A requires full-domain target, envelope, distance, and splice closure with only a fixed-constant change.

- [ ] **Step 2: Hash every artifact and reverify protected trees**

Freshly rerun the exact suite; validate 30 table fields; verify K0/Candidate/Master/bibliography/report bundles byte-for-byte.

- [ ] **Step 3: Append the controlling result to `DECISION_LOG.md`**

Keep 82%, zero human credit, and no paper-edit authorization explicit.

- [ ] **Step 4: Write `PROJECT_STATE.md` last**

After this write, perform only read-only hash, timestamp, terminal-count, and state-tail checks.

## Plan self-review

- Spec coverage: all authority, freeze, 30 fields, cap branches, raw law, likelihood/TV, M1, splice dependencies, exact falsifiers, hostile audit, four terminals, percentage, and next-decision constraints are assigned.
- Placeholder scan: no `TODO`, `TBD`, generic “similar” step, or unspecified test remains.
- Type consistency: all exact checker inputs use `Fraction`; `d_rho^star` is fixed before `n`; all lower constants are named `c_q,rho^star` and remain independent of budgets and public pairs.
