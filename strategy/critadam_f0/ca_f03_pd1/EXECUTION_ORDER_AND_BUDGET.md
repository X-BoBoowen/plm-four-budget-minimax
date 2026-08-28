# Hypothetical Execution Order and Frozen Budget

## Authorization status

No execution is authorized. The limits below would have applied only if
D1--D5 all passed and a separate PI execution authority were later issued.
Because the design fails before execution, the operative budget is `0`.

## Frozen order

1. recheck all authority and immutable-slice hashes;
2. test hostile-family legality, beginning with the fixed-gap height budget;
3. check first-step criticality and exact nonautonomous Adam recurrence;
4. seek the single negative invariant or recovery-time certificate;
5. on a complete negative certificate, kill `CA-F03` and stop;
6. enter the positive budget only if the frozen hostile mechanism is
   **mathematically refuted as a falsifier**, not merely unfound;
7. audit `CB-F03` and its exact horizon summation;
8. perform a hostile proof audit;
9. issue one execution terminal.

The current design stops at Step 2: the required fixed-`kappa`,
`M->infinity` family fails legality. This is not permission to skip to Step 6.

## Maximum hypothetical resources

- Human derivation: at most `32 researcher-hours` and `20 pages` of working
  derivation across both routes.
- Exact symbolic recurrence/continuity checker: one program, at most `400`
  nonblank source lines, exact rational or closed-form arithmetic, at most
  `1 CPU-hour` and `1 GiB` memory.
- Interval-certified inequality or finite-horizon induction checker: one
  program, at most `600` nonblank source lines, at most `8 CPU-hours` and
  `4 GiB` memory.
- Floating high-precision locator: only a mode of the interval checker, at
  most `12` predeclared parameter tuples, at least `256` bits precision, and
  at most `2 CPU-hours`. It may nominate a certificate target only.
- Combined compute ceiling: `11 CPU-hours`; combined elapsed execution window:
  `48 hours` after a separate authority.

These are two evidentiary routes, not three programs. The locator cannot
become an independent search route, and unused negative budget cannot enlarge
the positive budget.

## Test and evidence discipline

Before implementation, the future executor would write:

- a known legal cell and join test;
- a deliberately illegal gap/domain/join test;
- a rational-versus-high-precision consistency test;
- a recurrence residual and interval-enclosure test;
- a failure test showing that a finite numerical oscillation is rejected as
  a certificate.

Outputs must be separated as `EXACT SYMBOLIC`, `CERTIFIED INTERVAL`, or
`FLOATING HEURISTIC`. A floating non-hit does not support `CB-F03`; solver
failure does not exclude a falsifier; finite-`M` success does not prove the
uniform theorem. No broad grid, adaptive family redesign, schedule change,
or post-hoc parameter window is allowed.

## Stop rules

- Any authority/hash mismatch: stop.
- Any class, gap, full-domain, criticality, or scaling failure: reject the
  hostile family and stop; do not repair it.
- Any complete same-class failure certificate: kill `CA-F03` and stop.
- Exhausted negative search without a mathematical refutation: no positive
  credit, but the pre-reserved positive budget may be used only if the design
  terminal had authorized execution.
- Any need for a second central positive mechanism: stop and reject.
- Budget exhaustion, timeout, or solver error: `INCONCLUSIVE`, never a
  mathematical conclusion.

