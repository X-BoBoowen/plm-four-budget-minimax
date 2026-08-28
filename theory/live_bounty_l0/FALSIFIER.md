# Falsifier audit

## LB1 falsifiers

The strongest falsifier acts before mathematics: the controlling source does not
pose an exact high-dimensional residual. The one-dimensional questions are
resolved, and the general source already contains an `O(p)` axis-path bridge.
Therefore a random-hypersurface calculation, however correct, would fail source
derivation. No “absence of counterexample” reasoning is used.

Had an exact residual existed, the required attacks would have been multiple
roots, vanishing gradients, tangencies, singular coefficient laws, adaptive
dependence, standard Kac–Rice/coarea/Crofton/tube absorption, and failure of the
boundary-to-regret implication. These were not instantiated because doing so
would violate the no-probe-on-ineligible-status rule.

## LB2 lower-fork falsifiers

| Attack | Outcome |
|---|---|
| Point functions might give large cardinality at VC 1 | Known approximate-private constant-order learner; fatal. |
| Thresholds might amplify `log|C|` | Known `tilde O(log* N)` behavior; fatal. |
| Direct products of thresholds might amplify hardness | Exact product-threshold theorem gives a far smaller private upper; fatal for this mechanism. |
| Use pure-DP communication lower bounds | Privacy-quantifier mismatch; forbidden. |
| Use the online mistake lower bound | Online lower bounds are not private sample lower bounds; forbidden. |
| Rely on properness | Frozen learner may be improper; proper-only hardness is irrelevant. |
| Choose large `delta` | Frozen negligible-`delta` regime prevents a vacuous privacy claim. |
| Confuse computation and samples | The target is information-theoretic sample complexity; runtime results are adjacent only. |
| Miscompute VC or cardinality | Proved exactly and exhaustively checked for all `k<=3,N<=4`. |

## Decisive result

The frozen natural construction slate is exhausted without a positive lower-
bound certificate. This kills the slate, not LB2 itself. Any positive continuation
would need a new hard class and a new approximate-private lower-bound mechanism,
which violates the single-breakthrough selection gate.

