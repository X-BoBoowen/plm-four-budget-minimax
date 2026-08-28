# Exact ordered-core atlas for n=4

Status: `EXACT SYMBOLIC THEOREM — GATE 2 PASSES`.

## 1. Domain

Write `u=p_1` and `v=p_2`.  The ordered core is the closed triangle

\[
\mathcal C_4={(u,v):v\ge1/8,\ u\ge v,\ 2u+v\le1\},
\]

with vertices `(1/8,1/8)`, `(7/16,1/8)`, and `(1/3,1/3)`.
The last inequality is exactly `p_0=1-u-v>=u`.

The atlas consists of one closed cell: the whole triangle.  There is no
unproved grid-to-continuum step.

## 2. Four legal counts

Use the fixed count basis

\[
b_0=(0,4,0),\quad b_1=(1,1,2),\quad
b_2=(2,1,1),\quad b_3=(3,1,0).
\]

In edge coordinates their empirical mass vectors are `(1,0)`, `(1/4,1/2)`,
`(1/4,1/4)`, and `(1/4,0)`.  All are legal repeated selections from the
three positive-mass atoms on the core.

Let `d=8u-5`, which is strictly negative because
`u<=(1-v)/2<=7/16<5/8`.  Define

\[
\begin{aligned}
w_0&=\frac{(8u-1)(16u-7)}{21d},\\
w_1&=-\frac{16v(8v-1)}{7d},\\
w_2&=\frac{16v(8u+16v-9)}{7d},\\
w_3&=-\frac{16Q(u,v)}{21d},
\end{aligned}
\]

where

\[
Q(u,v)=8u^2+24uv-15u+24v^2-24v+7.
\]

## 3. Exact moment identity

Direct expansion gives the four polynomial identities

\[
\sum_{j=0}^3w_j=1,
\]

\[
\sum_{j=0}^3w_j(q_{j,1}-u)^2=\frac17u(1-u),
\]

\[
\sum_{j=0}^3w_j(q_{j,1}-u)(q_{j,2}-v)=-\frac17uv,
\]

\[
\sum_{j=0}^3w_j(q_{j,2}-v)^2=\frac17v(1-v).
\]

Equivalently,

\[
\sum_{j=0}^3w_j(b_j/4-p)(b_j/4-p)^T=\frac17M(p).
\tag{N4}
\]

Thus the Loewner slack is identically the zero matrix.  Its diagonal entries,
off-diagonal and determinant vanish as polynomial identities; PSD is not being
inferred from diagonals alone.

## 4. Weight nonnegativity on the complete cell

Because `d<0`:

1. `w_0>=0`: on the core `u>=1/8` and `u<=7/16`, so
   `(8u-1)>=0` and `(16u-7)<=0`.
2. `w_1>=0`: `v>=1/8`, hence `-16v(8v-1)<=0`.
3. `w_2>0`: `u,v<=1/3`, hence
   `8u+16v-9<=8-9=-1<0`.
4. `w_3>0`: it remains to prove `Q>0`.

The Hessian of `Q` is

\[
\begin{pmatrix}16&24\\24&48\end{pmatrix}\succ0,
\]

so the minimum on the triangle occurs either at its unconstrained minimizer
or on the boundary.  The unconstrained minimizer `(3/4,1/8)` lies outside the
core.  The three edges give:

- `v=1/8`, `u in [1/8,7/16]`: `Q` is decreasing and its minimum is
  `Q(7/16,1/8)=21/32`;
- `u=v in [1/8,1/3]`: `Q=56u^2-39u+7` is decreasing there and its minimum is
  `Q(1/3,1/3)=2/9`;
- `2u+v=1`, `u in [1/3,7/16]`: again
  `Q=56u^2-39u+7`, whose minimum at `u=39/112` is `47/224`.

Therefore `Q>=47/224>0`, proving all weights nonnegative throughout the
closed triangle.

## 5. Coverage, boundaries and permutations

The one-cell definition is exactly the conjunction of the three ordered-core
inequalities, so its union covers `C_4` by definition.  No CAD solver status is
used.

- At `v=1/8`, `w_1=0`.
- At `u=1/8` or `u=7/16`, `w_0=0`.
- No denominator vanishes on the cell.
- Formula (N4) is continuous on all three edges and vertices; dropping a zero
  weight produces the same boundary law.

For an arbitrary, unordered mass vector with all masses at least `1/8`, sort
the three atoms, apply the ordered formula, then apply the inverse permutation
to every count vector.  Congruence/permutation preserves (N4), giving all six
permutation images with compatible tie boundaries.  At a tie, either ordering
produces a valid certificate; uniqueness of the law is not required.

## 6. Selector and independent certificate

The coefficients are rational functions of the input masses and can be
evaluated with exact rational arithmetic when masses are rational.  For a
specified PSD geometry `G`, (N4) implies that the weighted average of the four
losses equals `tr(GM(p))/7`; inspecting the four legal counts returns one with
loss at most that average.  This is an `O(1)` selector after sorting the three
masses.

`validation/planarsel_k2/planarsel_k2_certificates.py` independently evaluates
the formula and exact moment residual.  A denominator-96 mesh of all 331
ordered-core rational points is a regression test, not the coverage proof; the
symbolic identities and sign analysis above certify the continuum.

## 7. Gate verdict

The positive Gate-2 requirement is met by a one-cell, four-count exact
symbolic atlas.  Combined with the rare-face theorem and dominant corner, this
certifies the complete planar upper bound for `n=4`, but it does not by itself
settle any core `C_n` for `n>=5`.
