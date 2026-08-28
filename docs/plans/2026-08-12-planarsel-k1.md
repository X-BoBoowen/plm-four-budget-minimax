# PLANARSEL-K1 execution plan

> **Scope:** Execute the already PI-approved, immutable K1 protocol to exactly
> one legal terminal.  This plan is administrative; it does not amend
> `strategy/planarsel_k1/KERNEL_PROTOCOL.md`.

**Success criterion:** produce a fully audited Terminal A--F decision with all
mandated mathematical, computational, collision, and state artifacts; modify
no K0 file; write `PROJECT_STATE.md` last.

## 1. Duality gate

- Write `theory/planarsel_k1/MINIMAX_DUALITY.md`.
- Prove/refute finite-dimensional minimax equality, `2x2` PSD reformulation,
  singular-boundary reduction, and the at-most-four support statement.
- Specify independently verifiable primal/dual residuals.

## 2. Tests before falsifier

- Write `validation/planarsel_k1/SEARCH_SPEC.md` and failing-first unit tests.
- Test known feasible (`n=2,3`), invalid PSD/normalization, rational-versus-
  float consistency, all-count-vector enumeration, and residual schema.
- Implement only the minimal enumerator/optimizer needed for `n=4,5,6`.
- Preserve exact/certified/heuristic labels and complete outputs.

## 3. H1 construction

- Prewrite invariants, indispensable lemmas, support, failure modes, and K0
  relationship for the three allowed internal strategies.
- Deepen only the first strategy producing an exact nonstandard lemma.
- Produce either an all-`n` proof, a structural refutation, a reusable
  infinite-regime partial, or an honest no-advance boundary.

## 4. Collision and proof audits

- Inspect no more than 15 new primary full texts through the frozen cutoff.
- Compare the mandated theorem fields in the source ledger/collision matrix.
- Complete assumption, proof, tightness, and adversarial Reviewer-2 audits.

## 5. Terminal and integrity

- Write `strategy/planarsel_k1/FINAL_DECISION.md` and all remaining required
  artifacts.
- Run tests and independent certificate checks.
- Rehash every K0 file against the pre-K1 snapshot.
- Update `DECISION_LOG.md`, then write `PROJECT_STATE.md` last.
- After that write, run only read-only verification.
