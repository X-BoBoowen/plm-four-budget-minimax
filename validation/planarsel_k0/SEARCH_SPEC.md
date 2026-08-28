# PLANARSEL-K0 falsifier search specification

**Frozen before any PLANARSEL search program was written or run.**

## Purpose and non-purpose

The sole computation attacks conjectures produced by H1 at `n=3` for support
sizes `m=2,...,6`.  It may produce exact lower witnesses, certified interval
bounds, or heuristic counterexamples.  A non-hit, timeout, optimizer failure,
or sampled maximum is never an upper-bound proof.

## Finite selector certificate

For fixed support size `m`, every allowed sequence is represented exactly by
a count vector

```math
k\in\mathbb Z_{\ge0}^m,\qquad \sum_i k_i=3.
```

There are `binomial(m+2,m-1)` such vectors.  Thus the selector minimum is an
exact finite enumeration for exact rational coordinates and masses.  The
continuous outer search over coordinates/masses is not finite and will be
reported only as heuristic unless a separate interval certificate is given.

## Representations and labels

- `EXACT_RATIONAL`: Python integer fractions; mean, variance, every count
  error, minimum, and ratio are exact.
- `CERTIFIED_INTERVAL`: directed interval enclosure with an explicit package
  and precision.  No such label may be emitted by ordinary floating point.
- `HEURISTIC_FLOAT`: double-precision random/local search only.

Every reported candidate must include masses, coordinates, mean, variance,
the minimizing count vectors, numerator, `R_3`, support size, count-vector
cardinality, and arithmetic label.

## Frozen exact test cases

1. Two-point feasible witness `{0,(1,0)}`, masses `(5/6,1/6)`: numerator
   `1/36`, variance `5/36`, ratio `1/5`.
2. Three-point feasible equilateral-Gram witness with masses
   `(7/9,1/9,1/9)`: numerator `1/27`, variance `5/27`, ratio `1/5`.
3. Four-point feasible witness `{0,u,v,u+v}`, masses `(22,2,2,1)/27`:
   numerator `1/27`, variance `2/9`, ratio `1/6`.
4. Equal-mass equilateral triangle: count `(1,1,1)` gives exact numerator
   zero.
5. Invalid zero/negative mass, zero variance, wrong coordinate dimension, and
   masses not summing to one must fail explicitly.
6. Rational-to-float conversion must agree within `1e-12` on all exact test
   outputs, without upgrading the float result to exact.
7. Residual output must include mass-sum, positivity, variance, and the exact
   count total for each minimizing count.

## Heuristic attack families

For each `m=2,...,6`, use seeded Dirichlet positive masses and bounded
standard-normal coordinates, remove translation and scale, enumerate all
three-count vectors, and retain the largest ratios.  Include explicit rare-
mass and nearly collinear perturbations.  A second local differential-
evolution pass may optimize the largest seeded candidate for each `m`.

The coordinate box and random seed are diagnostics, not theorem assumptions.
No claim of global optimality is allowed.  A ratio strictly above a proposed
constant by more than `1e-8` is only a heuristic counterexample until replaced
by exact rational or certified interval data.

## Stop and failure semantics

- A reproducible exact rational candidate above a proposed theorem constant
  is a valid falsifier certificate.
- A certified interval lower endpoint above the constant is a valid falsifier
  certificate.
- A float candidate triggers rational reconstruction/interval follow-up.
- Program exception, NaN, invalid residual, solver failure, or timeout is a
  computation failure, never mathematical infeasibility.
