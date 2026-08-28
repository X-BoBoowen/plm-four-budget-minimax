# PLM-4B-UPPER-R2 Test Ledger

## TDD record

1. The standard-library test was created before the implementation.
2. The first valid red run failed with
   `ModuleNotFoundError: No module named 'selector_regression'`.
3. The minimal selector implementation was then added.
4. The green run completed six tests with zero failures.

An earlier attempted runner found that `pytest` was not installed; that was an
environment error rather than a behavioral red test, so the suite was changed
to the Python standard library before the valid red run.

## Covered fixtures

- exact denominator-eight budget grid: 6,561 points;
- `V<=W<=4V`;
- selected target at most `2W`;
- all-zero budgets;
- P1 and mirror faces;
- G14 `a>>t` and `b>>s` regimes;
- O/R tie convention;
- large-`s`/small-`t` and large-`t`/small-`s` fallback certificates;
- log-threshold/small-`n` fallback;
- positive denominator-safe tuning;
- exact R1 counterexample routing to O with no D procedure.

## Result

`6/6 TESTS PASS; EXACT_GRID_POINTS=6561; R1_ROUTE=O`.

## Evidence boundary

The suite checks only deterministic algebra, branch logic, and registered
fixtures. It does not test HCS concentration, initial-fit rates, weight
optimization, or expected-risk claims.
