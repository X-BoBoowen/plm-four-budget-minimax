# SCIENTIFIC-RESET-R6 Probe Rules

**Status:** frozen at `2026-08-12T12:31:15.2272774+08:00`.

## 1. Eligibility order

Programs pass, in order: G0 historical exclusion; G1 native importance; G2 exact formulation; G3 parameter/quantifier sanity; G4 preliminary theorem collision; G5 R-A--R-F gauntlet; G6 ML-specific nonreducibility witness; G7 at most two coupled bridges; G8 natural witness; G9 ICLR paper floor; G10 bounded executability. Any fatal failure is terminal and cannot be scored away.

## 2. Pre-probe freeze

For each G10 survivor, create before derivation or computation:

- `FROZEN_TARGET.md`
- `STANDARD_REDUCTION_AUDIT.md`
- `NONREDUCIBILITY_WITNESS.md`
- `DEPENDENCY_GRAPH.md`
- `PROBE_PROTOCOL.md`
- `PROOF_PROBE.md`
- `FALSIFIER.md`
- `CERTIFICATE_AUDIT.md`
- `RESULT.md`

The first five freeze target, exact quantifiers, positive/negative certificates, proof routes, no-drift boundary, and stopping conditions. They cannot be materially edited after observation.

## 3. Execution cap

Per Program: one B1 probe, one B2 probe if declared, one nonreducibility-witness probe, one one-sided falsifier, and one exact/certified CPU validation. Allowed methods are analytic proof, rational arithmetic, SymPy, interval arithmetic, justified finite enumeration, symbolic recurrence, and small deterministic simulations explicitly labeled heuristic. GPU use is forbidden.

## 4. Certificate semantics

- `ANALYTIC`: complete argument for the frozen finite or general statement.
- `EXACT FINITE`: exhaustive/symbolic certificate after proving finite reduction.
- `CERTIFIED BOUND`: rigorous interval/rational enclosure.
- `HEURISTIC`: floating simulation or non-exhaustive search.
- `NON-HIT — ZERO EVIDENCE`: no witness found without completeness.
- `EXECUTION FAILURE — ZERO SCIENTIFIC EVIDENCE`: timeout, solver or program failure.

No floating grid is “exact”; absence of a counterexample never proves a theorem.

## 5. Positive signal

A signal requires all five: a nontrivial analytic lemma/characterization/counterexample/invariant; direct progress toward the frozen Main Theorem; not automatic from an audited standard reduction; no hidden third bridge; and preservation of the ML-specific witness. Routine algebra, a standard substitution, a weaker toy with unknown lift, a curve, outline, non-hit, or drifted theorem is not a signal.

## 6. Testing rule

Any validation code is written test-first. Tests must include a known positive instance, a known negative/violating instance, exact-versus-float consistency where floats are used, and certificate/residual output. Program failure is not mathematical infeasibility.

