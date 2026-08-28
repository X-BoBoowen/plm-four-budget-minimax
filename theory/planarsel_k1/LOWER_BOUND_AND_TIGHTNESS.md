# Lower bound and tightness audit

## All-budget lower bound

For every integer `n>=2`, the two-point masses

\[
 \left(1-\frac1{2n},\frac1{2n}\right)
\]

have mean halfway between the denominator-`n` grid points `0` and `1/n`.
The nearest squared error is `1/(4n^2)` and the variance is
`(2n-1)/(4n^2)`, so

\[
 R_n=\frac1{2n-1}.
\]

The genuinely planar equilateral family with masses

\[
 p=\left(1-\frac{2}{3n},\frac1{3n},\frac1{3n}\right)
\]

has nearest empirical means at the three adjacent denominator-`n` vertices,
squared numerator `1/(3n^2)`, and variance `(2n-1)/(3n^2)`.  Thus it also
attains `R_n=1/(2n-1)`.  This rules out explaining the lower constant solely
by an embedded line.

Consequently

\[
 F(2,n)\ge\frac{2n}{2n-1}\qquad(n\ge2).
\]

These constructions and their nearest-grid checks are preserved K0/source
assets and receive no new K1 novelty credit.

## Tightness of the K1 partial theorem

The covariance-domination factor `1/(2n-1)` is exact on every certified
half-population mass, because the hypergeometric calculation is an equality.
At masses that are also scalar or planar lower witnesses, tracing against the
corresponding rank-one or equilateral Gram matrix shows that the best count
vector cannot improve the factor.

The unbiasedness threshold is also coordinatewise tight.  If
`p_i=1/(2n)`, then `np_i=1/2`; a Bernoulli count in category `i` has minimum
variance `1/4`, exactly the diagonal required by
`n^2M(p)/(2n-1)`.  If `p_i<1/(2n)`, the integer second-moment inequality
`K_i^2>=K_i` makes an unbiased certificate impossible.

## Global tightness boundary

The matching lower bound does not establish the conjectured upper bound for
arbitrary real masses.  K1's exact upper mechanism is tight on
`p in Gamma_{2n}` and the inherited dominant corner, but no proof bridges
their complement.  Therefore K1 does not certify global equality for any new
fixed `n` and does not claim a new value of `F(2,n)`.
