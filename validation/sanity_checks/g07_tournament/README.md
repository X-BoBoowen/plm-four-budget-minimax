# G07 Phase 3A Validation Notes

## Decision

No Phase 3A enumerator was implemented.

The I01/I02 shared probe was resolved for all three preregistered family attempts
by exact symbolic algebra. A rational grid would not be an exact audit of the
continuous feature, transition, backup-parameter, or asymptotic scaling spaces,
and no proof reduced the remaining global search to finitely many vertices,
policies, or piecewise-linear cells. Implementing a search would therefore add
only heuristic evidence and could not establish feasibility or infeasibility.

## Evidence Labels

- **EXACT SYMBOLIC RESULT:** used for the three analytic family calculations.
- **CERTIFIED RATIONAL BOUND:** reserved for reproducible one-sided bounds; none
  was needed in the exact-fork audit.
- **FLOATING-POINT ESTIMATE:** none produced.
- **SEARCH NON-RESULT:** the three audited mechanisms yield no counterexample;
  this does not prove I01 or disprove I02 outside those mechanisms.

## Code-Authorization Gate

The frozen protocol authorizes code only if an analytic probe leaves a
preregistered gate undecided and a finite-reduction theorem is available. That
condition is false here. The empty `exact_fork/` and `outputs/` directories are
intentional; no placeholder program, fabricated certificate, or meaningless
test was created.

If a future amendment supplies a valid finite reduction, tests must precede the
implementation and cover:

1. one known feasible instance;
2. one known constraint violation;
3. rational-versus-float consistency;
4. the complete residual schema.

Solver failure, timeout, and numerical instability would be recorded as tool
failures, never as mathematical infeasibility.
