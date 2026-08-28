# K2 Executable Theorem-Reduction Audit

## Standard for collision

A direct or routine collision exists only if substitutions plus standard
inequalities produce the K2 theorem without a new public-class membership,
common-family, variance, or minimax-access lemma.

## R1: Appendix A.1 lower

Its lower is exactly `q+AB+M`. On `(a,0;0,t)` with `a>>t`, it gives order
`q+at^2`, while K2 gives the additional order `t^2`. On `(0,s;b,0)` it lacks
the explicit P-oriented family even where other terms can coincide in order.
No parameter substitution creates the missing summands.

**Verdict:** no lower reduction.

## R2: TAME Proposition 2.3

The proposition uses one shared sparse class and one stochastic radius. Giving
that class enough richness to realize the stochastic side also gives the
other nuisance the same class complexity. It cannot certify arbitrary
separate pairs `(a,s)` and `(b,t)`, including one singleton side.

**Verdict:** no four-budget lower reduction.

## R3: TAME Theorem 3.1

This reduction succeeds for the upper, after using the source's class-based
initial-fit guarantees, inflating only the reference critical radius by the
display threshold, integrating the tail, and clipping. The two branches give
`T_mu` and `T_pi`; Appendix A.1 gives `A,D`.

This does not collide with K2's lower theorem. A one-sided upper plus algebra
cannot manufacture a minimax lower.

**Verdict:** executable upper ancestor; not a characterization collision.

## R4: Jin--Syrgkanis

Substituting anchored `L2` radii `u,t` or `v,s` produces a product-shaped
separation. The experiment, however, gives fixed anchors/neighborhoods, while
K2 gives the learner public classes it may refit and constrains the complete
difference classes at every localization radius. A new deficiency argument or
explicit finite realization is required. K2 supplies the latter separately
for O and P.

**Verdict:** nonroutine transplantation, not direct.

## R5: Jin--Mackey--Syrgkanis

The binary-treatment PLM theorem is the nearest channel-level ancestor.
Standard substitution does not build one public class pair, prove its
localized complexity, or keep the P orientation above the source's residual
variance floor. The P construction's `1/4` contraction and its two distinct
kernels are additional obligations.

**Verdict:** proof-mechanism lineage, not theorem collision.

## R6: BKW

The target/loss change and public-class bridge are both nonstandard. Reusing a
fuzzy-hypothesis template is not an executable reduction.

**Verdict:** no direct reduction.

## Final reduction verdict

`NO DIRECT OR ROUTINE LOWER/CHARACTERIZATION REDUCTION FOUND; GLOBAL UPPER REDUCES TO PRIMARY TAME THEOREM 3.1`.

This is a theorem-field result, not an inference from search non-hits and not
a claim of priority.

