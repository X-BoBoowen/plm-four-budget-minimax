# SYMCURR-K0 validation

All validation is CPU-only.  Exact claims use Python `Fraction`; NumPy is used
only in the explicitly heuristic Newton candidate generator.

## Test-first record

1. Initial RED: 17/17 tests failed because all three production modules were
   absent.  The failures covered cyclic/noncyclic classes, phase intertwining,
   symmetry invariance, gate equality, fixed-gate control, functional
   specialization, tangent/transverse blocks, width, scaling neutrality,
   stability certificates, cycle residuals, and search escalation semantics.
2. First GREEN: 17/17 passed after the minimal exact implementation.
3. Search-engine RED: 3/3 tests errored because the frozen grammar and Newton
   functions were absent.
4. Search-engine GREEN: 20/20 aggregate tests passed.
5. The transverse-transport theorem was independently checked on a nonperiodic
   rational symmetric path; aggregate suite now contains 21 tests.

The temporary heap-summary failure in a one-off heuristic script arose because
tied scalar scores caused Python to compare dictionary payloads.  The rerun
sorted a list by the scalar score only.  No mathematical or production-code
claim depends on that failure.

## Scope

Exact tests cover width 2/3, strict/inactive/equality gates, tangent versus
transverse stability, identical paired starts, cyclic and noncyclic words,
functional rather than label specialization, fixed-gate controls, and exact
cycle residuals.  Heuristic search outputs are never promoted to certificates.

