# Mechanism Interpretation: Opposing Stochastic Capacity

Status: `INTERPRETATION AUDITED AGAINST VALIDATED FORMULAS AND HARD FAMILIES`.

## Core insight

Classical product-rate intuition is incomplete when approximation and
stochastic errors are budgeted separately. An approximation error can
interact with the other nuisance's learnability only up to that nuisance's
stochastic capacity:

\[
O=t(a\wedge t),\qquad P=s(b\wedge s).
\]

This is not merely notation. Each minimum changes an exponent on a nonempty,
positive-thickness regime and is forced by an information-theoretic family.

## Why `t(a wedge t)` is not `at`

For `a<=t`, the term is the familiar product `at`. For `a>t`, increasing
outcome approximation beyond `t` no longer increases this orientation's
minimax price: the term is `t^2`. The O hard family makes the outcome signal
amplitude `u=a wedge t`, while the propensity dictionary has
`log p` proportional to `n t^2`. Keeping the two fuzzy mixtures close forces
the hidden outcome amplitude not to exceed the same scale that funds the
propensity uncertainty. The target separation is order `tu`; hence the
minimum is an information constraint, not an estimator clipping rule.

## Why P is an independent orientation

The P construction relocates the high-cardinality dictionary to the outcome
class and approximates propensity by a singleton. Binary-treatment residual
variance is not symmetric with outcome noise: the propensity perturbation is
contracted by an explicit factor `1/4`, and the two labels have distinct
variance and Gram-kernel obligations. Its raw-mass and centered-channel
certificates were recomputed independently. Thus `s(b wedge s)` has the same
conceptual duality but is not a formal symmetry corollary.

## Where truncation changes the rate

Truncation changes the oriented exponent whenever `a>t` or `b>s` and the
corresponding oriented term is not hidden below `q+AB+M` or the other
orientation. For example, with `a` constant, `b=s=0`, and
`n^-1/4 << t << 1`, the true order is `t^2`, whereas untruncated `at` is
order `t`. Conversely, deleting O entirely on the ray `a=t=n^-1/8` predicts
`n^-3/8` instead of the true `n^-1/4`. The P analogues hold independently.

## Why four budgets matter

Two total nuisance radii erase whether error is approximation or stochastic.
That erasure loses both the cutoff location (`a=t` or `b=s`) and the direction
of the hard interaction. The four-budget split tells whether a poor outcome
class is genuinely rate-limiting or already beyond what the propensity
learner can statistically expose, and vice versa.

## ML consequence

With declared class-dependent budgets, the theorem supports two concrete
diagnostics:

1. do not diagnose an `at` or `bs` penalty past the opposing stochastic
   capacity; further approximation improvement there may not change the
   dominant oriented minimax term;
2. choose the public O/R route by total-budget orientation rather than by an
   unavailable realized nuisance error.

This can guide black-box class comparison and allocation of approximation
versus estimation effort. It is not an adaptive procedure: if valid budgets
are not known, the current theorem describes the oracle phase diagram but
does not tell the learner how to estimate its cell. Unknown-budget adaptation
is a natural future extension, not a missing premise smuggled into the result.

## Limits of the insight

The formula does not say every nuisance product is truncated, does not remove
the anchored `AB` and common-stochastic `M` terms, and does not claim a
computational separation. The structural algebra shows rate equivalence;
only the hard families show that the two cutoffs are unavoidable.

