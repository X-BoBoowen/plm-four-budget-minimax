# Exact four-category covariance certificate

## Theorem

Let `p_0>=p_1>=p_2>=p_3>0`, `sum_i p_i=1`.  There is a probability law on at
most seven legal count vectors `k in Z_+^4`, `sum_i k_i=3`, such that, for
`Q=(K_1,K_2,K_3)/3`,

\[
 \mathbb E[(Q-p)(Q-p)^\top]=\frac15M(p). \tag{3}
\]

Thus (CD4) holds with equality for every interior mass vector.

## Chart I: dominant mass `p_0>=4/9`

Use the four counts and weights

| count | weight |
|---|---:|
| `(3,0,0,0)` | `(9p_0-4)/5` |
| `(2,1,0,0)` | `9p_1/5` |
| `(2,0,1,0)` | `9p_2/5` |
| `(2,0,0,1)` | `9p_3/5` |

All weights are nonnegative and sum to one.  Exact entrywise expansion gives
(3).  This is the `n=3,d=3` instance of the reusable dominant-category lemma:
for denominator `n`, use the all-zero-category count and each count moving one
selection from category zero to category `i`, with respective weights

\[
 \frac{n^2p_0-(n-1)^2}{2n-1},\qquad
 \frac{n^2p_i}{2n-1}.
\]

It is valid for any number of categories whenever
`p_0>=(n-1)^2/n^2`, and its target-centred second moment is
`M(p)/(2n-1)`.

## Chart II: balanced middle, `p_0<4/9` and `p_2>=1/6`

Use

| count | weight |
|---|---:|
| `(0,0,3,0)` | `(6p_2-1)/10` |
| `(0,1,1,1)` | `3p_3/5` |
| `(0,2,1,0)` | `(6p_1-1)/10` |
| `(1,0,1,1)` | `6p_3/5` |
| `(1,1,1,0)` | `(3p_1+3p_2-3p_3+1)/5` |
| `(2,0,1,0)` | `(6p_0+3p_2-2)/5` |
| `(2,1,0,0)` | `(1-3p_2)/5` |

Ordering gives `p_2<=1/3`, `p_1>=p_2>=1/6`, and
`6p_0+3p_2-2>=6/4+3/6-2=0`; every other numerator is visibly nonnegative.
The weights sum to one.  Expanding the six independent entries of the moment
matrix yields `M(p)/5` exactly.

## Chart III: split regime, `p_0<4/9` and `p_2<1/6`

Use

| count | weight |
|---|---:|
| `(3,0,0,0)` | `1/10` |
| `(2,1,0,0)` | `3(3p_0-1)/5` |
| `(1,1,1,0)` | `9p_2/5` |
| `(1,1,0,1)` | `9p_3/5` |
| `(1,2,0,0)` | `(18p_1-3)/10` |

Here `p_2,p_3<1/6` and `p_0<4/9` imply
`p_1>1-4/9-1/6-1/6=2/9>1/6`.  Ordering then gives `p_0>1/3`.
Thus all weights are nonnegative; they sum to one, and exact expansion again
gives (3).

## Completeness

The three conditions are mutually exclusive and exhaustive on the ordered
interior simplex.  Boundary equalities are included in either adjacent chart;
zero coefficients may be removed.  An arbitrary mass vector is permuted into
ordered form, certified there, and permuted back.  Proper faces are handled
by active-support reduction, not by retaining illegal counts.

## Reusable category-splitting lemma

Suppose a categorical denominator-three certificate has
`E Q_r=3p_r/5` for a category `r`.  Split its mass into
`((1-theta)p_r,theta p_r)`.  Conditional on the old count `K_r=3Q_r`, split
its selected occurrences binomially with probability `theta`.  The old
moment is carried through by the linear aggregation map.  Conditional noise
adds

\[
 \frac{\mathbb E K_r}{9}\theta(1-\theta)vv^\top
 =\frac{p_r\theta(1-\theta)}5vv^\top,
\]

which is exactly one fifth of the covariance increment caused by splitting a
category.  Chart III is the audited planar denominator-three certificate
after aggregating categories 2 and 3, followed by this split.  This is a real
dimension-lifting principle, not an isolated symbolic cell.  It does not by
itself prove the general `d<=n` conjecture because the required marginal
identity need not persist under arbitrary repeated splits.

## Exact checks

The supplied rational implementation verifies weight sums, nonnegativity and
all nine moment residual entries.  A denominator-36 ordered rational grid was
also replayed as a regression test, but the continuum proof is the displayed
case partition and algebra, not the grid.

