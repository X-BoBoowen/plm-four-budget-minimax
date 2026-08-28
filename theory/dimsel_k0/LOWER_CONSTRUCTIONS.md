# Exact lower-construction tournament

Every displayed loss is `(q-p)^T G(q-p)`.  All arithmetic is rational.  The
minimum divided by `tr(GM)` is exactly `1/5` in all four preregistered
families; none gives strict dimension separation.

## 1. Embedded two-point equality

Take `p=(5/6,1/6,0,0)` and the one-dimensional Gram `G=[1]` on active
categories 0 and 1.  Grouping the full 20 formal count vectors by `k_1`
gives errors `25/36` (10 vectors with `k_1=0`), `1/4` (6 with `k_1=1`),
`1/36` (3 with `k_1=2`), and `1/36` (1 with `k_1=3`).  Only the four vectors
with `k_2=k_3=0` are selectable; their errors are, in order,
`25/36,1/4,1/36,1/36`.  Thus numerator `=1/36`, variance `=5/36`, ratio
`=1/5`.  It is an exact boundary family but not full-dimensional.  The
one-dimensional source theorem supplies its parameterized analogues.

## 2. Full-dimensional one-dominant tetrahedra

### Representative

Take

\[
 p=(11/20,3/20,3/20,3/20),\qquad
 G_{ii}=1,\quad G_{ij}=1/18\ (i\ne j).
\]

`G` is positive definite.  The complete 20-loss table is:

| count(s) | loss |
|---|---:|
| `(0,0,0,3)`, `(0,0,3,0)`, `(0,3,0,0)` | `89/120` |
| `(0,0,1,2)`, `(0,0,2,1)`, `(0,1,0,2)`, `(0,1,2,0)`, `(0,2,0,1)`, `(0,2,1,0)` | `1043/3240` |
| `(0,1,1,1)` | `121/1080` |
| `(1,0,0,2)`, `(1,0,2,0)`, `(1,2,0,0)` | `107/360` |
| `(1,0,1,1)`, `(1,1,0,1)`, `(1,1,1,0)` | `283/3240` |
| `(2,0,0,1)`, `(2,0,1,0)`, `(2,1,0,0)`, `(3,0,0,0)` | `3/40` |

The rows contain respectively `3+6+1+3+3+4=20` counts.  The numerator is
`3/40`, the variance is `3/8`, and the ratio is `1/5`.

### Parameter family

For

\[
 p=(1-3a,a,a,a),\quad 1/18<a\le1/6,
\]

take an equicorrelated Gram with diagonal one and off-diagonal
`rho=(1-6a)/(12a)`.  Its eigenvalues are `1-rho` (twice) and `1+2rho`, hence
it is positive definite on the stated interval.  The all-zero-category count
and the three one-move counts have common loss `a/2`; exact classwise
subtraction shows every other loss exceeds it, with the potentially tight
gaps `2/9`, `(1-6a)/(54a)`, and `(1-6a)/(18a)` and the remaining positive
gaps including `1/(27a)` and `2/3`.  The variance is `5a/2`, so this is an
infinite full-dimensional equality family.  The endpoint `a=1/6` is allowed;
the lower endpoint is excluded only to retain positive definiteness.

## 3. Two-level family

Take

\[
 p=(3/8,3/8,1/8,1/8),\qquad
 G=\begin{pmatrix}0&0&0\\0&24/5&8/5\\0&8/5&24/5\end{pmatrix}.
\]

The complete table is:

| count(s) | loss |
|---|---:|
| `(0,0,0,3)`, `(0,0,3,0)` | `17/5` |
| `(0,0,1,2)`, `(0,0,2,1)` | `89/45` |
| `(0,1,0,2)`, `(0,1,2,0)`, `(1,0,0,2)`, `(1,0,2,0)` | `19/15` |
| `(0,1,1,1)`, `(1,0,1,1)` | `5/9` |
| remaining ten counts | `1/5` |

The remaining ten are `(0,2,0,1)`, `(0,2,1,0)`, `(0,3,0,0)`,
`(1,1,0,1)`, `(1,1,1,0)`, `(1,2,0,0)`, `(2,0,0,1)`,
`(2,0,1,0)`, `(2,1,0,0)`, `(3,0,0,0)`.  Thus all 20 are accounted for.
The numerator is `1/5`, variance is `1`, ratio is `1/5`.  `G` has rank two,
so the geometry collapses to a planar mechanism; the two-level mass pattern
alone does not force a new three-dimensional obstruction.  Varying the first
two identical masses while preserving this null direction gives a planar
parameter family, not a full-dimensional one.

## 4. Fully asymmetric full-dimensional family

Take

\[
 p=(31/50,3/20,13/100,1/10),\quad
 G=\begin{pmatrix}
93/25&1/5&9/25\\
1/5&69/22&17/20\\
9/25&17/20&987/400
\end{pmatrix}.
\]

Exact leading principal minors are positive, so `G` is positive definite.
Let `m=17783/88000`.  The four counts `(3,0,0,0)`, `(2,1,0,0)`,
`(2,0,1,0)`, `(2,0,0,1)` have loss `m`.  The exact gaps `loss-m` for the
other 16 counts are:

| count | gap | count | gap |
|---|---:|---|---:|
| `(0,0,0,3)` | `329/200` | `(0,0,1,2)` | `1667/1800` |
| `(0,0,2,1)` | `532/495` | `(0,0,3,0)` | `23/11` |
| `(0,1,0,2)` | `17/24` | `(0,1,1,1)` | `47/150` |
| `(0,1,2,0)` | `389/495` | `(0,2,0,1)` | `74/75` |
| `(0,2,1,0)` | `206/225` | `(0,3,0,0)` | `62/25` |
| `(1,0,0,2)` | `329/600` | `(1,0,1,1)` | `17/90` |
| `(1,0,2,0)` | `23/33` | `(1,1,0,1)` | `2/25` |
| `(1,1,1,0)` | `2/45` | `(1,2,0,0)` | `62/75` |

Hence all 20 losses are exact and the four stated counts are precisely the
minimum set.  The variance is `17783/17600=5m`, so the ratio is `1/5`.
Positive definiteness and every strict inactive gap persist under a small
open perturbation of the rational parameters; solving the four active
equalities yields a local full-dimensional equality cell.  The displayed
rational point alone already attains the global lower bound without a limit.

## Tournament verdict

The embedded and two-level families recover lower-dimensional mechanisms.
The dominant and asymmetric witnesses are genuinely full-dimensional and
attain `1/5`, certifying `F(3,3)>=6/5`.  No family yields a strict
counterexample to dimension stability.

