# Four-category formulation for `F(3,3)`

## 1. Native object

For a finite positive-variance distribution `P` on `R^3`, with mean `mu`,
write

\[
 R_3(P)=\frac{\min_{x_1,x_2,x_3\in\operatorname{supp}P}
 \|\tfrac13(x_1+x_2+x_3)-\mu\|_2^2}
 {\mathbb E\|X-\mu\|_2^2}.
\]

Repetitions are allowed.  The exact target is
`F(3,3)=1+sup_P R_3(P)`.  Zero-variance laws have zero unnormalised error and
are omitted from the ratio.

## 2. Reduction to at most four original atoms

The governing source's Proposition 2 supplies, for every `P`, a law `P'`
supported on at most four points of `supp(P)` such that

\[
 \mathbb E_{P'}X=\mathbb E_PX,\qquad
 \operatorname{Var}(P')\le \operatorname{Var}(P).
\]

The numerator for `P'` is minimized over a subset of the triples available
for `P`, so it is no smaller.  Hence, whenever the denominators are positive,

\[
 R_3(P)\le R_3(P').
\]

If `P'` has zero variance, its support is a singleton and the common-mean
condition makes the original best error zero as well.  Thus a uniform bound
on all laws with at most four active atoms proves the same bound for every
finite `P`.  This is an inherited reduction, not a new contribution.

## 3. Barycentric form

Let the active atoms be `x_0,...,x_3`.  Translate `x_0` to zero and put the
edge vectors into a matrix `A=[x_1-x_0,x_2-x_0,x_3-x_0]`.  Its Gram matrix is
`G=A^T A >= 0`; singular `G` exactly covers affine dependence.  With masses
`p_0,...,p_3`, use edge coordinates

\[
 p=(p_1,p_2,p_3)^\top,\qquad
 M(p)=\operatorname{diag}(p)-pp^\top.
\]

For a count vector `k in Z_+^4` with `sum_i k_i=3`, let
`q=(k_1,k_2,k_3)/3`.  There are
`binom(3+4-1,4-1)=20` such vectors.  Direct expansion gives

\[
 \mathbb E\|X-\mu\|^2=\operatorname{tr}(GM(p)),\qquad
 \|A(q-p)\|^2=(q-p)^\top G(q-p).
\]

Consequently

\[
 R_3(p,G)=\frac{\min_{q\in\Gamma_3^{(4)}}(q-p)^\top G(q-p)}
 {\operatorname{tr}(GM(p))}.
\]

The formula includes rank-one, rank-two and full-rank geometries.  It does
not require the four atoms to be affinely independent.

## 4. Faces and support discontinuity

If a mass is zero, that category is absent and no count using it is legal.
Delete it before forming the count grid and covariance.  With three active
atoms the already audited planar theorem gives `R_3<=1/5`; with two active
atoms the one-dimensional theorem gives the same bound; with one atom the
unnormalised error is zero.  This avoids the two invalid operations of
inverting singular `M` and selecting a zero-mass atom.

No continuity assumption is needed at a face: each boundary law is handled
on its own active support.  Interior sequences approaching a face are covered
by the interior certificate.  Nonattainment of `sup_P` is harmless because
the upper bound is pointwise and the lower bound below is attained by an
interior four-atom law.

## 5. Symmetry convention

Every positive mass vector may be permuted so that
`p_0>=p_1>=p_2>=p_3>0`.  Permuting categories sends legal count vectors to
legal count vectors and congruently permutes the categorical covariance.
Therefore an exact certificate on the ordered simplex, together with its
permutation image, is sufficient for every interior mass vector.

## 6. Quantifier-complete upper statement

The statement proved in this round is:

> For every finite positive-variance distribution `P` on `R^3`, there exist
> three (not necessarily distinct) support points whose empirical mean has
> squared error at most one fifth of the variance.

The randomized count laws used to prove the statement are existence
certificates: if their average target-centred loss matrix is at most `M/5`,
at least one count in their support has scalar loss at most
`tr(GM)/5` for every fixed `G>=0`.

