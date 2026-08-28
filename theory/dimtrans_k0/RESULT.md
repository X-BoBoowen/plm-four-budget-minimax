# DIMTRANS-K0 mathematical result

## Strict infinite lower family

For every integer `n>=4`, let

\[
 a_n={2(5n+4)\over5n^2(n+1)},\qquad
 b_n={5n^2-5n-8\over5n(n+1)}
\]

and use the primal-dual quantities in
`PARAMETRIC_PRIMAL_DUAL_CERTIFICATE.md`.  The frozen categorical SDP has the
exact point value

\[
 c_n={25n^3-20n^2-53n-16\over
 2(5n+4)(5n^3-12n^2+3n+12)}.
\]

Its separation from the one-dimensional benchmark is

\[
 c_n-{1\over2n-1}=
 {(3n+5)(5n^2-15n-16)\over
 2(2n-1)(5n+4)(5n^3-12n^2+3n+12)}>0. \tag{1}
\]

All denominator factors are positive for `n>=4`; the only non-immediate
numerator factor equals four at `n=4` and increases thereafter.  A PSD Gram
realization of rank `n` and the mean-loss identity therefore give

\[
 \boxed{F(n,n)\ge1+c_n>{2n\over2n-1}\quad\text{for every }n\ge4.}
\]

This is a lower bound, not an equality claim for the global `F(n,n)`.

Together with the inherited exact cells for `n=1,2,3`, Equation (1) certifies
the requested diagonal equality-to-strict transition at four.

## Asymptotics

Exact expansion at infinity is

\[
 c_n={1\over2n}+{2\over5n^2}+{6\over25n^3}
 -{106\over125n^4}+O(n^{-5}),
\]

\[
 c_n-{1\over2n-1}={3\over20n^2}+{23\over200n^3}
 -{1821\over2000n^4}+O(n^{-5}).
\]

The rational factorization (1), not the asymptotic series, proves the sign.

## Status

`EXACT INFINITE THEOREM SIGNAL; NOT NOVELTY-CLEARED; ZERO IDEA/PROGRAM/PAPER CREDIT`.
