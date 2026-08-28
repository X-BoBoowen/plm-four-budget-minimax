# Sharp upper bound at the first unknown planar cell

## Theorem

For every finitely supported positive-mass probability measure `P` on
`R^2` with `V_P>0`,

```math
R_3(P)\le\frac15.
```

Together with the exact L1 or L2 construction, this gives

```math
F(2,3)=1+\sup_PR_3(P)=\frac65.
```

## Step 1 -- global support reduction

The source convex-function Caratheodory proposition gives a measure `Q` on at
most three points of `supp(P)` with the same mean and `V_Q<=V_P`.  Since the
selector for `P` has every option available to the selector for `Q`,
`R_3(P)<=R_3(Q)`.  This is pointwise and does not assume attainment,
bounded coordinates, rational masses, or general position.

One point has zero variance.  A collinear two- or three-point `Q` is covered
by the source one-dimensional theorem, which gives `R_3(Q)<=1/5`.  It remains
to treat a noncollinear three-point distribution.

## Step 2 -- exact triangle/Gram form

Label the masses `p_0>=p_1>=p_2>0`, put vertex zero at the origin, and use
the two edge vectors as a basis.  Write `p=(p_1,p_2)^T` and let `G` be their
positive-definite Gram matrix.  The variance and a count-vector error are

```math
V_Q=\operatorname{tr}(GM(p)),\qquad
M(p)=\operatorname{diag}(p)-pp^\top,
```

```math
\left\|\sum_i(q_i-p_i)v_i\right\|^2=(q-p)^\top G(q-p),
```

where `q=(k_1/3,k_2/3)` and `k_0+k_1+k_2=3`.

It is enough to place nonnegative weights summing to one on feasible grid
points so that

```math
\mathbb E[(q-p)(q-p)^\top]=\frac15M(p). \tag{MC}
```

Indeed, tracing (MC) against arbitrary `G\succeq0` shows that the average
squared selection error is `V_Q/5`; at least one supported count vector has
error no larger than that average.  The weights are only a proof certificate;
the selected training points remain unweighted.

## Step 3 -- explicit two-regime moment certificate

### Regime I: `p_0>=4/9`

Use count vectors

```text
(3,0,0), (2,1,0), (2,0,1)
```

with respective weights

```math
\alpha_0=\frac{9p_0-4}{5},\qquad
\alpha_1=\frac{9p_1}{5},\qquad
\alpha_2=\frac{9p_2}{5}.
```

They are nonnegative and sum to one.  In edge coordinates, their first raw
moment is `(3p_1/5,3p_2/5)`, their diagonal second raw moments are
`(p_1/5,p_2/5)`, and their cross second moment is zero.  Centering at `p`
gives entrywise

```math
\frac15
\begin{pmatrix}p_1-p_1^2&-p_1p_2\\-p_1p_2&p_2-p_2^2\end{pmatrix}
=\frac15M(p).
```

### Regime II: `p_0<4/9`

Use count vectors

```text
(3,0,0), (2,1,0), (1,1,1), (1,2,0)
```

with weights

```math
\beta_0=\frac1{10},\quad
\beta_1=\frac{3(3p_0-1)}5,\quad
\beta_2=\frac{9p_2}5,\quad
\beta_3=\frac{18p_1-3}{10}.
```

The largest mass satisfies `p_0>=1/3`, so `beta_1>=0`.  Moreover,
`p_1>5/18>1/6`: otherwise `p_1+p_2<=2p_1<=5/9`, contradicting
`p_1+p_2=1-p_0>5/9`.  Thus `beta_3>=0`; all other weights are plainly
positive.  Direct summation gives total weight one.

The first raw moment in edge coordinates is
`((1+3p_1)/5,3p_2/5)`.  The second raw moments are

```math
\mathbb E q_1^2=\frac{3p_1}{5},\qquad
\mathbb E q_2^2=\mathbb E q_1q_2=\frac{p_2}{5}.
```

After centering, the diagonal entries are
`(p_i-p_i^2)/5` and the cross entry is `-p_1p_2/5`, proving (MC).

The boundary `p_0=4/9` is covered by Regime I (where `alpha_0=0`) and is
also obtained by continuity of the identities.  Ties in the sorted masses
are harmless: choose any consistent ordering and relabel the count vectors.

## Structural lemma and selection method

**Three-category denominator-three quadratic moment lemma.**  For every
probability vector on three categories there is an explicitly computable
distribution supported on at most four denominator-three empirical measures
whose second moment about the target probability is exactly one fifth of the
categorical covariance matrix.

The identity is uniform over every positive-semidefinite quadratic form and
hence over every Euclidean embedding, including singular/collinear limits.
It yields a deterministic selector by evaluating the three or four listed
count vectors and taking the best.  Coupled with the source sparsification,
the procedure is polynomial-time for a finite dataset.

This lemma is reusable for any ambient Hilbert space when the target measure
has at most three support points and for any quadratic loss induced by a PSD
form.  It does not, by itself, prove the conjectured all-`n` planar formula.

## General-`n` attempt and stopping point

The analogous conjecture is a moment domination on the denominator-`n`
simplex grid with constant `1/(2n-1)`.  The corner regime has an exact
certificate: if one mass `p_0` satisfies
`1-p_0<=(2n-1)/n^2`, mix the all-zero count vector with the two vectors that
move one count away from category zero, using weights
`n^2p_i/(2n-1)`.  The same entrywise calculation gives exact covariance
`M(p)/(2n-1)`.

Outside that corner, the `n=3` four-point certificate above closes the only
remaining sorted-mass regime.  Exploratory finite-grid algebra at `n=4,5`
found multiple changing active bases but no result-blind, uniform formula;
those observations are heuristic route diagnostics, not a theorem.  No
general-`n` upper bound sharper than the source `1/n` is claimed here.
