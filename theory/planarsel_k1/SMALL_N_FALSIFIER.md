# Adversarial n=4,5,6 falsifier

## Outcome

No certified counterexample was produced.  This is a search non-hit, not a
proof of the conjecture.  Exact positive certificates were produced for the
pre-existing dominant corner and for new half-population grid examples, but
no continuous mass-simplex atlas was certified for `n=4` or `n=5`.

## Finite geometry optimizer

For a fixed interior `p`, the normalized primal was transformed to
`H>=0,tr(H)=1`.  Every `2x2` density matrix was parameterized by the unit disk

\[
 H(x,y)=\frac12\begin{pmatrix}1+x&y\\y&1-x\end{pmatrix},
 \qquad x^2+y^2\le1.
\]

Each count vector gives an affine function of `(x,y)`.  The heuristic solver
evaluates all lower-envelope candidates induced by three-plane
intersections, pairwise plane intersections with the circle, and single-plane
circle maxima.  This is a finite geometric reduction for fixed floating
`p`, but floating arithmetic prevents upgrading its optimum to exact evidence.
Every nominated rational `(p,G)` is therefore rechecked separately against
all `binom(n+2,2)` count vectors using fractions.

## Search frame and results

For each budget, 272 sorted rational/seeded adversarial mass points covered
balanced masses, the exact planar lower family, four boundary scales,
integer-crossing grids of denominators 12, 18, 24, and 30, and 120 seeded
Dirichlet points.  The complete output is
`validation/planarsel_k1/output/falsifier_summary.json`.

| `n` | count vectors | worst floating `p` | normalized value | target | active counts | rational recheck |
|---:|---:|---|---:|---:|---|---|
| 4 | 15 | `(0.8703591667,0.0695412755,0.0600995577)` | `0.1428571428571429` | `1/7` | `(3,0,1),(3,1,0),(4,0,0)` | PSD rational `G`; exact slack `-52414931743988986906099 / 245483351193499871100252154077327452586` |
| 5 | 21 | `(11/15,1/6,1/10)` | `0.11111111111111119` | `1/9` | eleven counts tied under rank-one `G` | exact slack `0`; `G=diag(0,100/9)`, `tr(GM)=1` |
| 6 | 28 | `(19/24,1/8,1/12)` | `0.09090909090909094` | `1/11` | thirteen counts tied under rank-one `G` | exact slack `0`; `G=diag(0,144/11)`, `tr(GM)=1` |

There were zero floating slacks above `10^-9`.  The `n=5,6` exact equalities
are one-dimensional sharp witnesses embedded in the planar categorical
problem; they are not new upper certificates.  The `n=4` rationalized
full-rank candidate falls strictly below the target.

## Exact positive checks

For each `n=4,5,6`, the dominant-corner planar lower mass

\[
 p=(1-2/(3n),1/(3n),1/(3n))
\]

has a three-count-vector rational certificate with zero `2x2` slack.  These
checks reproduce the K0 all-`n` corner formula and are regression controls,
not K1 advances.

The new half-population certificates use:

- `n=4`, `p=(1/2,1/4,1/4)`, population counts `(4,2,2)`;
- `n=5`, `p=(2/5,3/10,3/10)`, population counts `(4,3,3)`;
- `n=6`, `p=(1/3,1/3,1/3)`, population counts `(4,4,4)`.

For each, all hypergeometric weights are exact rationals, sum to one, and the
computed matrix slack is identically zero.  The complete coefficient and
principal-minor records are in `output/cd_checks.json`.

## Attempted n=4,5 mass-simplex atlases

The exact equality-basis extractor enumerates every four-count subset, solves
the four rational moment equations, and retains nonnegative coefficients.
On 60 rational denominator-30 masses per budget it found equality bases at
all tested points.  However, even the enumeration-order first basis produced
27 distinct supports for `n=4`, 47 for `n=5`, and 46 for `n=6`.

This does **not** certify an atlas.  No proof was obtained that:

1. the sampled bases cover every real mass in a cell;
2. their coefficient sign regions cover the whole simplex;
3. determinant signs match on cell boundaries;
4. permutation images and integer-crossing boundaries are compatible; or
5. a basis family has complexity uniform in `n`.

The first failed positive constraint is therefore continuous cell coverage,
not rational feasibility at tested points.  Calling the rational grid a CAD
or exact atlas would be false.

## Constraint-by-constraint counterexample audit

- **Masses:** all heuristic masses are interior; rational rechecks sum exactly
  to one.
- **Geometry:** every promoted rational `G` is symmetric PSD; `tr(GM)>0`.
- **All count vectors:** 15, 21, and 28 values are exhaustively retained.
- **Strict separation:** none exists; exact worst slacks are nonpositive.
- **Residuals:** trace normalization, minimum-count residual, disk residual,
  active set, and minimum eigenvalue are in the output.

Hence there is no object eligible for a counterexample theorem or Terminal B.
