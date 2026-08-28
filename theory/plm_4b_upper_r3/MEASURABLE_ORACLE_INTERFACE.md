# Measurable Approximate-Oracle Interface

Status: `M1 CONSTRUCTED; EQUIVALENCE TO LITERAL ARBITRARY CLASSES NOT PROVED`.

## Initial ERMs

Let `(g_j)_{j>=1}` be the frozen countable pointwise-dense representation;
for the joint outcome ERM, pair it with an enumeration of
`Q intersect [-3,3]`. Every resulting empirical loss `L_j(Z_1:n)` is Borel.
Its countable infimum `L_*` is Borel, and

\[
j_* = \min\{j:L_j\le L_*+\tau_n\}
\]

is an integer-valued measurable map. If the infimum is not attained, the set
is still nonempty by the definition of infimum. Pointwise density and the
fixed envelope imply, by dominated convergence, equality of represented and
full-class population approximation infima; finite empirical losses and
Rademacher suprema also agree.

## O finite-dimensional program

If the treatment vector is nonzero, choose the first index attaining
`max_i|T_i|`; this index is measurable. Parameterize `P_n(Ta)=1` by solving
that coordinate and enumerate rational values of the other `n-1`
coordinates. Under M1, `H_mu` is a finite convex supremum because every
difference function has the fixed envelope. It is therefore continuous on
the finite-dimensional normalization hyperplane. Adding the quadratic gives
a continuous coercive objective there. The rational parameterization is
dense, so first-within-`tau_n` selection is Borel and has the required
objective tolerance. If all `T_i=0`, the registered zero output is measurable.

## R finite-dimensional program

Under M1, `H_pi` is likewise finite and convex, hence continuous on `R^n`.
The positive quadratic term makes the full objective coercive. Enumerating
`Q^n` and taking the first point within `tau_n` of the countable infimum
yields a Borel approximate minimizer.

Thus every branch output and the final clipping are ordinary sample-measurable.

## M2 and M3 audit

- Outer probability makes nonmeasurable suprema auditable but does not turn
  an arbitrary optimizer into a measurable estimator.
- Universal measurable selection requires at least a standard-Borel coding
  and analytic objective graph. Those properties are not consequences of a
  literal arbitrary set of functions.

## Exact restriction and materiality

M1 requires a pointwise measurable/separable representation. This is a
standard empirical-process convention and introduces no statistical
smoothness, convexity, compactness or star-shapedness. All finite K2 lower
families satisfy it, so the lower theorem remains in the restricted model.

However, not every arbitrary set-valued class admits a countable pointwise
dense representation, and no theorem can infer an analytic graph from an
unstructured set. Therefore R3 cannot prove that M1 leaves the literal outer
supremum over all arbitrary Appendix classes unchanged. The restriction is
foundational rather than substantive for ordinary ML classes, but it is a
real formal narrowing of the stated arbitrary-class quantifier. Terminal A's
equivalence gate fails; the analytic upper remains valid under M1.
