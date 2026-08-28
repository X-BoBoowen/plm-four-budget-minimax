# G3 exact-score oracle lower-bound audit

## Entry and frozen family

G3 was eligible only after the formal G1 and G2 obstructions.  The only frozen
family was

\[
 p_h=(1-\rho)p_0+\rho\delta_{z_h},
\]

with public `p_0`, polynomial support radius, and a common polynomial-norm
rank-one NSD penalty intended to suppress the public component while retaining
the hidden atom.

An algorithm may make adaptive queries `(sigma_t,x_t)`.  In the source model a
response is an exact vector.  In the tolerance model the query also specifies
`k_t`, costs at least its encoding/output length, and returns a vector within
`2^{-k_t}`.  A query lower bound would need a distribution over `h` and a Yao
argument showing that every polynomial transcript leaves target output laws
indistinguishable.

## Amplification forces a visible rare weight

For `A=-lambda uu^T` and `||x||<=C`,

\[
 -\|A\|_2C^2\le x^\top A x\le0.
\]

Write `M=||A||_2 C^2`.  Even if the hidden atom has zero penalty and the public
component receives the most favorable possible suppression,

\[
 p_h^\star(\{z_h\})
 \le {\rho\over \rho+(1-\rho)e^{-M}}.
\]

Therefore constant hidden target mass implies

\[
 \rho\ge c_0 e^{-M}
\]

for a constant `c_0>0`.  Since both `||A||` and `C` are polynomial, resolving
`rho` requires only polynomially many bits.  A doubly exponentially rare atom
could defeat finite precision, but a polynomial-norm tilt could not amplify it
to a constant output-distribution gap.

## Low-signal score query exposes the hidden first moment

Let `a=sqrt(1-sigma^2)` and query at `y=0`.  Direct differentiation of the
Gaussian convolution gives

\[
 s_{\sigma,h}(0)= {a\over\sigma^2}
 {\mathbb E_{p_h}[X e^{-a^2\|X\|^2/(2\sigma^2)}]
  \over
  \mathbb E_{p_h}[e^{-a^2\|X\|^2/(2\sigma^2)}]}.
\]

The public version is known.  For `aC` small, the difference from it has leading
term proportional to

\[
 a\rho(z_h-\mathbb E_{p_0}X)
\]

and a uniform remainder `O(a^3 C^3)`.  If useful target laws require hidden
atoms separated by `1/poly(N)`, choose rational/algebraic `a=2^{-poly(N)}` so
that the remainder is below one quarter of the leading separation.  The query
encoding and the precision needed to read the result are polynomial because
`log(1/rho)<=M+O(1)=poly(N)`.

For the canonical symmetric instance `p_0=delta_0` and equal-norm codewords,
the formula is exact:

\[
 s_{\sigma,h}(0)=
 {a\rho e^{-a^2\|z_h\|^2/(2\sigma^2)}
  \over
  \sigma^2[(1-\rho)+\rho e^{-a^2\|z_h\|^2/(2\sigma^2)}]},z_h.
\]

One exact response reveals the direction of `z_h`; polynomial precision does
so whenever codewords are polynomially separated.  Thus the intended Yao
transcript is not indistinguishable.

## Exact obstruction and disposition

In the exact-real model, analytic nonzero differences are visible and the
frozen rare-component family supplies no exact transcript collision.  In the
tolerance model, the energy-range argument prevents choosing a rare weight
below all polynomial precision while maintaining a constant target gap.
Exponentially many possible hidden atoms alone is not a query lower bound.

**Disposition:**

`G3 FAILED — THE FROZEN RARE-COMPONENT FAMILY LEAKS ITS HIDDEN MOMENT AT
POLYNOMIAL PRECISION; NO YAO INDISTINGUISHABILITY CERTIFICATE EXISTS.`

This failure is specific to the frozen G3 family and is not a universal upper
bound for arbitrary score-oracle bases.

