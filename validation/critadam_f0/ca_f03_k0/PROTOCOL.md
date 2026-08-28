# CA-F03-K0 Validation Protocol

## Scope

Validation serves only the frozen clipped-tangent family and exact
bias-corrected recurrence in `KERNEL_PROTOCOL.md`. It cannot change the
family, schedule, locator set, acceptance polynomial, or evidentiary meaning.

## Evidence labels

- `EXACT_ANALYTIC`: algebra or an exact closed-form identity;
- `CERTIFIED_INTERVAL`: outward-rounded enclosure or a rigorously checked
  induction inequality;
- `FLOATING_LOCATOR`: arbitrary-precision trajectory used only to locate
  phases and possible failure modes;
- `INCONCLUSIVE`: timeout, non-hit, solver failure, or wrapping failure.

Only the first two labels may enter a dynamics certificate. A locator output
cannot be relabeled after observation.

## Test-first rule

The tests are written and run before either implementation. The first run
must fail because `critadam_k0` does not yet exist. Required tests cover:

1. exact endpoint value and gradient matching;
2. the outer branch, including a deliberately wrong unclipped tangent;
3. the exact first-step formula;
4. bias correction versus an uncorrected mutant;
5. scaled/raw recurrence agreement at an overflow-safe parameter;
6. the stationarity boundary `+/-pi/4`;
7. rejection of `FLOATING_LOCATOR` as certificate evidence;
8. symmetry and state-index consistency.

The certificate implementation, if needed, receives its own failing tests
before creation. All results are written under `outputs/` and preserve their
evidence label.

## Numerical discipline

The locator uses at least 100 decimal digits and only
`kappa={10,16,32,64}`. Exponential overflow is avoided through
`r=1/sqrt(exp(2kappa)-1)` and the scaled moments. No ordinary double result
supports a terminal. Locator non-hit, finite-prefix convergence, or an
apparent cycle is noncertifying.

