# Proof-event ledger schema

Frozen at: `2026-08-27T22:07:30.1617434+08:00`

Every event recorded in Appendix B and in the final audit must have these fields:

`Event | Definition | Conditioning sigma-field | Random variables | Failure bound | z range | Equations/lemmas using it`

The proof must distinguish at least:

| Required event family | Required role |
|---|---|
| `E_z^{proc}` | finite intersection of explicitly enumerated uniform localized multiplier/square-process calls made before fitted-index substitution |
| treatment comparator/fit event | B.7 and the exact empirical treatment-fit radius after scalar slack continuity |
| outcome comparator/fit event | B.9 and the exact empirical joint-fit radius after scalar slack continuity |
| `D_0` event | scalar Bernstein event making the O proof comparator well defined |
| O fixed-comparator event | fixed near-best residual and normalization concentrations |
| O weighted/conditional event | conditional weighted inequalities used in the five-term O identity |
| R denominator event | direct conditional Bernstein for `(u-e_pi(X))^2` given the second half |
| R fixed-comparator event | fixed near-best propensity residual concentration |
| R weighted/conditional event | conditional weighted inequalities used in the R identity |
| final O/R events | explicit finite intersections of the preceding events, each with a finite `K exp(-z)` failure bound |

The R-denominator row must state the conditioning field, why the fitted `e_pi` is fixed, conditional independence, the center `v+||e_pi||_2^2`, a deterministic envelope, a variance proxy, the allowed `z` range, and the constants implying B.27.

No sentence may attribute a comparator, scalar Bernstein, denominator, or fitted weighted event to `E_z^{proc}` unless that event is explicitly included in its definition. No infinite comparator-event intersection is permitted.

