# K4 Proof Audit

| Obligation | Evidence | Verdict |
|---|---|---|
| authorities immutable | specified hashes and post-check | PASS |
| law-nonempty compatibility | necessity/sufficiency construction | PASS |
| boundary tuple nonempty | explicit singleton M1 law | PASS |
| variance saturation | nonnegative zero-expectation argument | PASS |
| conditional signs | `u=+-B0`, mean zero | PASS |
| propensity collapse | simultaneous `T` envelope | PASS |
| PLM target identity | `beta=E[TY]/B0^2` | PASS |
| public estimator | clipped bounded sample mean | PASS |
| uniform expected risk | variance/Jensen bound `1/sqrt(2n)` | PASS |
| Q1 order | per-pair competitor, then outer supremum | PASS |
| positive budget cell | `(0,1,1,0)`, term equals one | PASS |
| contradiction | let `n` exceed `1/(2c_P^2)` | PASS |
| rational diagnostic | interior pass, 768 boundary nonnegativity checks | DIAGNOSTIC ONLY |

## Strongest Reviewer-2 attack

One might say that `v=B0^2` is an artificial boundary. It is nevertheless explicitly allowed, law-nonempty, and singled out by the requirement to cover every compatible singleton interval. The proposed theorem is uniform over fixed regularity tuples, so a single admitted tuple with a vanishing-rate universal estimator refutes the asserted positive P constant. Excluding it is a real stronger support/variance condition, not a constant adjustment.

## Scope

The audit refutes only the universal equal-variance P target. It does not prove an interior lower, refute the O term, decide inherited lower, assemble a global lower, modify Candidate-C1, or edit the manuscript.

