# ALS-HADAMARD-K1 validation protocol

**Status:** `PREREGISTERED AFTER MAIN PROTOCOL, BEFORE TEST EXECUTION OR IMPLEMENTATION`  
**Time:** `2026-08-10T19:16:00+08:00`

## Scope

Validation is a bounded audit aid, never a substitute for the analytic Gate A
or Gate C obligations. The only construction size used for exact tests is
`b=4, L=4`, hence `ell=2`, `s=8`, `r=16`, and `k=32`. The exact representation
uses `fractions.Fraction`; floating arithmetic is used only for agreement and
finite-difference checks.

## Test-first order

1. Write Gate-A tests against a nonexistent implementation and record the
   expected import failure.
2. Implement the minimum exact Walsh/construction/audit routines.
3. Require the known feasible construction to pass.
4. Require a deliberately rescaled invalid construction to fail independent
   reconstruction and fixedness residuals.
5. Require exact-rational and floating reports to agree after casting.
6. Require explicit residual fields for A1--A5 and all three ordered Grams and
   updates.
7. Before any Jacobian implementation, add an analytic-versus-finite-
   difference test and observe it fail.
8. Implement the minimum Jacobian audit and rerun the bounded suite.

## Authorized outputs

Only failing/passing test transcripts, exact Gate-A residuals, Jacobian
cross-checks, certified spectral summaries, and a few preregistered diagnostic
trajectories may be stored. Solver failure, timeout, non-hit, or ordinary
floating behavior is not a mathematical certificate.

## Prohibitions

No K0 grid, random Gaussian tensor, random initialization study, GPU, broad
simulation, parameter sweep, pseudoinverse repair, changed update order, or
automatic-differentiation-only stability claim.
