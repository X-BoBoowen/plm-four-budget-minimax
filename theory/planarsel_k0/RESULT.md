# PLANARSEL-K0 mathematical result

## Certified theorem

For every finitely supported positive-mass probability distribution `P` on
`R^2` with nonzero variance,

```math
R_3(P)\le\frac15.
```

The asymmetric two-point distribution with masses `(5/6,1/6)` and the
genuinely noncollinear equilateral distribution with masses
`(7/9,1/9,1/9)` both attain `R_3=1/5`.  Therefore

```math
\boxed{F(2,3)=\frac65}.
```

The upper bound covers every finite support size, arbitrary real positive
masses, collinear and noncollinear geometry, unbounded coordinates,
nonattainment, vanishing-mass sequences, and rare atoms escaping to
infinity.  It uses no numerical non-hit.

## New exact mechanism in this kernel

After the source-backed reduction to three original atoms, all triangle
geometry is an arbitrary PSD quadratic form `G` on the three-category
simplex.  For every three-category probability vector, one of two explicit
charts constructs a probability measure on at most four denominator-three
empirical vectors whose error second moment is exactly one fifth of the
categorical covariance.  Tracing this identity against `G` forces one
unweighted three-selection with squared error at most one fifth of the
variance.

This categorical moment certificate is exact and nontrivial, but its global
reuse is limited: it does not reduce higher-dimensional distributions to
three atoms and it does not supply the missing all-`n` planar certificate.

## General-`n` result boundary

The existing lower construction gives, for every `n`,

```math
F(2,n)\ge\frac{2n}{2n-1},
```

with a genuinely planar equilateral witness as well as an embedded-line
witness.  An upper covariance certificate with factor `1/(2n-1)` was found
only when a largest mass satisfies the recorded corner condition.  The
complementary mass regimes remain unresolved, so neither a matching general
upper bound nor a sharp general planar characterization is claimed.

## Literature and credit verdict

The theorem-level audit through `2026-08-12` found no direct statement or
simple reparameterization of the variance-normalized cell.  Tinarrage 2026
is the closest current neighbor but uses enclosing-ball radius rather than
target variance.  Search non-hits do not establish novelty.

The exact cell is nevertheless below the frozen ICLR paper floor.  A
Reviewer can still characterize the contribution as one isolated table cell
whose moment certificate is tailored to three categories and denominator
three.  Accordingly the result is preserved with mathematical correctness
credit but zero Idea, Program, paper, novelty, and allocation credit.

## Controlling terminal

`PLANARSEL-K0 PARTIAL MATHEMATICAL RESULT — ISOLATED CELL OR NONMATCHING
BOUND; PARK WITHOUT IDEA CREDIT`.
