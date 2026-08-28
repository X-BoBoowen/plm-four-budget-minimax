# Independent PLANARSEL-K2 proof audit

## 1. Rare-face implication audit

The two-point law's mean, variance and bias were recomputed from first
principles.  The target-centered moment includes bias squared.  Exact
off-diagonal cancellation makes the slack diagonal; both diagonal inequalities
are then independently proved.  Count legality follows from ordered masses,
not from a numerical sample.  The scalar inequality is reduced to a concave
quadratic on an exact interval and checked at both endpoints for every
`n>=4`.

**Most likely error checked:** using `theta(1-theta)<=1/4` without proving
`x(n-x)>=n/2`.  Both endpoint differences are displayed as positive
polynomials in `n`, and `n=4` is evaluated separately.

## 2. Core n=4 identity audit

The four coefficient functions were obtained by solving four exact moment
equations.  Substitution makes weight sum and all three symmetric moment
entries polynomial identities.  The Loewner slack is zero, so no determinant
sign is hidden.

All coefficient denominators have fixed negative sign on the core.  Three
numerators are controlled by linear endpoint inequalities.  The fourth is a
strictly convex quadratic; its constrained minimum is checked on all three
triangle edges, with global lower bound `47/224`.  Hence there is no sampled
sign inference.

**Most likely error checked:** a pointwise equality basis might fail between
grid points.  The one-cell sign proof and exact domain equality establish
continuous coverage; the denominator-96 mesh is only a regression test.

## 3. Boundaries and permutation audit

- rare/core threshold: both certificates include equality;
- dominant/rare threshold: overlap is exact;
- floor crossing: a weight vanishes and adjacent count laws agree;
- `p2->0`: third category is not selected and active-face reduction is
  respected;
- core vertices and ties: formulas remain finite; inverse permutations are
  legal and preserve the moment identity;
- rank-one `G`: Loewner equality/inequality includes the boundary of the PSD
  cone;
- anisotropic full-rank `G`: no conditioning bound occurs.

## 4. Independent computational verification

Tests were written before their corresponding certificate routines.  Exact
fraction code independently checks every count, coefficient, moment entry,
slack diagonal and determinant.  The `n=4` formula is replayed at all 331
ordered-core denominator-96 masses.  The proof does not rely on this finite
mesh.

The `n=4,...,20` falsifier uses 133 exact rational PSD geometries and between
33 and 69 exact rational masses per budget.  Every evaluated dual residual
enumerates all legal counts.  No strict violation is found; this remains a
finite non-hit.

## 5. All-n audit

The literal arbitrary-`n` extrapolation of the n4 basis is exactly falsified
as a nonnegative certificate at `n=5,p=(9/20,2/5,3/20)`, where one weight is
`-1/24`.  Pointwise alternative certificates prevent interpreting this as a
counterexample.  No proof establishes that finitely many alternative bases
cover every `C_n` uniformly in `n`.

## 6. Credit and terminal audit

Rare-face closure plus the exact complete `n=4` core meet Terminal C exactly.
Terminal A fails because (U) is open.  Terminal B fails because there is no
counterexample or phase family.  Terminal D understates the exact n4 result;
E and F contradict certified advances.  Mathematical correctness does not
automatically establish an ICLR paper floor or novelty.

