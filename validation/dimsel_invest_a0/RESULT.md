# DIMSEL-INVEST-A0 validation result

## Test-first record

1. `test_independent_replay.py` was written before the independent K0 replay
   implementation and initially failed because its module did not exist.
2. `test_a0_probe.py` was written before `a0_probe.py` and initially failed
   with `ModuleNotFoundError`.
3. The exact five-category certificate test was added before its constructor
   and initially failed with `ImportError`.

After implementation, the independent K0 suite has five passing tests and the
A0 suite has five passing tests.  Tests cover count cardinalities, known chart
points, a known infeasible condition, exact rational identities, the uniform
rational/float replay, residual reporting and the promoted primal/dual
certificate.

## Exact evidence

| Object | Result |
|---|---|
| Rooted mass cap | `7/16` |
| Uniform three-leaf block | `3/5>7/16`; all ten frozen aggregations infeasible |
| Uniform direct law | `S=M/16` exactly |
| Counterexample mass | `(3,3,3,3,13)/25` |
| Ten-count primal law | `S=(263/1824)M` exactly |
| PSD dual | `(175/76)P_A+(125/228)P_B`, rank four |
| Dual normalization | `tr(GM)=1` exactly |
| All 70 dual losses | minimum `263/1824`, attained by exactly ten counts |
| Strict margin | `263/1824-1/7=17/12768` |

## Floating evidence

CVXPY 1.6.7 with CLARABEL solved 114/114 frozen five-category instances.  No
solver failure occurred.  At the promoted mass, the solver returned
`0.144188596214`, simplex residual `8.20e-10` and PSD residual `2.10e-10`.
This floating output selected one rational reconstruction; it is not used as
the proof.  One of eight authorized reconstruction slots was consumed.

## Heuristic/non-hit evidence

Values at or below `1/7` in the other 113 instances have no theorem meaning.
No search non-hit, timeout or solver status is used to support a universal
claim.

