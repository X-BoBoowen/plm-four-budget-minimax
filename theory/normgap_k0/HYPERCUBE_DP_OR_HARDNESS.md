# G1: hypercube projection-state dynamic program

## Disposition

`G1-B — EXACT SYMBOLIC / PRESCRIBED-ACCURACY DP PROVED.`

This is an obstruction to the frozen bounded-weight hypercube reduction, not a
universal steering algorithm.

## Exact integer projection states

Consider

\[
 \pi_u(x)\propto\exp\{-\lambda(u^\top x)^2\},
 \qquad x\in\{\pm1\}^d,
\]

where `u_i in Z`, `lambda>0` is rational, and
`U=sum_i |u_i|`.  Signs of weights can be absorbed into a bijection on cube
coordinates, but the recurrence below also works without that preprocessing.

Let `N_i(s)` count sign assignments to the first `i` coordinates with signed
sum `s`.  Then

\[
 N_0(0)=1,\qquad
 N_i(s)=N_{i-1}(s-u_i)+N_{i-1}(s+u_i).
\]

All states lie in `[-U,U]`.  Negative weights merely exchange the two terms.
A zero weight produces `N_i(s)=2N_{i-1}(s)`, so multiplicity is retained
exactly.  Counts use at most `d+1` bits because their total is `2^d`.

The partition function has the exact finite symbolic representation

\[
 Z(u,\lambda)=\sum_{s=-U}^{U}N_d(s)e^{-\lambda s^2}.
\]

This is generally transcendental, so calling it an exact rational number would
be false.  The count vector plus the displayed exponential polynomial is an
exact symbolic output; `log Z` or `Z` can instead be returned to prescribed
accuracy.

## Backward messages and sequential sampling

For a prefix projection `r`, define

\[
 B_i(r)=\sum_{x_i,\ldots,x_d}
 \exp\!\left[-\lambda
 \left(r+\sum_{j=i}^d u_jx_j\right)^2\right].
\]

Then

\[
 B_{d+1}(r)=e^{-\lambda r^2},\qquad
 B_i(r)=B_{i+1}(r+u_i)+B_{i+1}(r-u_i).
\]

Given prefix sum `r`,

\[
 \Pr(X_i=b\mid X_{<i})
 ={B_{i+1}(r+b u_i)\over
 B_{i+1}(r+u_i)+B_{i+1}(r-u_i)},\qquad b\in\{\pm1\}.
\]

Thus one exact table supplies all sequential conditionals.

## Stable numerical implementation

Store `L_i(r)=log B_i(r)`.  The recurrence is

\[
 L_i(r)=m+\log(1+e^{-|a-b|}),\quad
 a=L_{i+1}(r+u_i),\ b=L_{i+1}(r-u_i),\ m=\max(a,b).
\]

To achieve joint TV error `eta`, evaluate each log message to additive
`O(eta/d)`.  The log-sum-exp map is 1-Lipschitz in the sup norm.  For a gap
larger than `log(poly(d,U)/eta)`, replacing `exp(-gap)` by zero incurs only the
allocated error.  Hence evaluation never needs a mantissa whose length scales
with the numerical value `lambda U^2`; only

\[
 O(\operatorname{bitlen}(\lambda)+\log U+\log(dU/\eta))
\]

bits of exponent/mantissa bookkeeping are needed.  Standard arbitrary-
precision `exp` and `log1p` evaluation therefore gives all log messages in

\[
 O\!\left(dU\,\operatorname{poly}
 (\operatorname{bitlen}(\lambda),\log U,\log(dU/\eta))\right)
\]

bit operations.

The logistic map from a log-message difference to a Bernoulli probability is
`1/4`-Lipschitz.  If conditional `i` is approximated within `eta/d`, the
standard sequential maximal coupling gives

\[
 \operatorname{TV}(\widehat\pi_u,\pi_u)
 \le\sum_{i=1}^d \eta/d=\eta.
\]

On the cube, diameter squared is `4d`; a TV coupling then yields

\[
 W_2(\widehat\pi_u,\pi_u)
 \le 2\sqrt{d\,\operatorname{TV}(\widehat\pi_u,\pi_u)}.
\]

Choose `eta<=epsilon_W^2/(4d)` for `W_2<=epsilon_W`.

## Runtime and the reward norm

For `A=-lambda uu^T`, `||A||=lambda||u||_2^2` and
`U<=sqrt(d)||u||_2`.  In the source-like regime `lambda>=1`,

\[
 U\le\sqrt{d\|A\|_2},
\]

so the DP is polynomial in `d`, `||A||_2`, and logarithmic accuracy.  For a
general rational `lambda<1`, `||A||` alone need not control the chosen integer
factorization `u`; the frozen G1 grammar separately requires polynomially
bounded weights, and the correct runtime includes `bitlen(lambda)` and `U`.

## Complexity interpretation

PARTITION is weakly NP-hard: its familiar projection-state algorithm is
pseudo-polynomial in coefficient magnitude.  Restricting every coefficient to
`poly(N)` makes `U=poly(N)`, and the distribution above becomes sampleable in
polynomial time to prescribed TV/Wasserstein accuracy.  Trying to encode many
constraints by positional digits either makes the scalar range/norm
superpolynomial or makes the minimum nonzero residual exponentially small, in
which case a polynomial norm cannot create a constant Gibbs gap.

The exact conclusion is only:

> The source uniform-hypercube PARTITION family, and its bounded-integer
> scalar-projection variant, has a pseudo-polynomial partition-function and
> sequential-sampling algorithm in coefficient magnitude.

It does **not** show that an arbitrary source-legal score-oracle base
distribution can be steered efficiently.

