# Outcome-Stochastic x Propensity-Approximation Lower Bound

## Theorem P

There is a universal constant `c_P>0` such that, for every integer `n>=1`
and every `(a,s,b,t) in [0,1]^4`,

\[
m(n,(a,s),(b,t))\ge c_P\,s(b\wedge s).
\tag{P.1}
\]

This is a separate construction. It is not obtained by exchanging the words
outcome and propensity in Theorem O, because the binary treatment residual
variance imposes a one-sided safety obligation.

## Nonparametric construction

Assume `n>=16` and `s^2>=q=n^{-1/2}`. Put

\[
r=s,\quad v=b\wedge s,\quad \eta=v/4,\quad
\gamma=r/64,\quad \Delta=\eta\gamma,
\]
\[
N=2n,\qquad p=\lceil e^{4Nr^2}\rceil.
\]

The public classes are

\[
F_\mu=G_\mu=\{\sigma\gamma\phi_j\},
\]
\[
G_\pi=\{0\},\qquad
F_\pi=\{0\}\cup\{\sigma\eta\phi_j\}.
\tag{P.2}
\]

Both labels have `mu=sigma gamma phi_j`. Label zero uses
`(beta,pi)=(0,sigma eta phi_j)`; label one uses `(beta,pi)=(Delta,0)`.

## PLM, variance, and observation certificates

The same binary conditional form as in Theorem O is used. All masses are
nonnegative because `eta<=1/4`, `gamma<=1/64`, and
`Delta<=1/256`. More importantly, the treatment residual variance is

\[
1-\eta^2\ge15/16
\]

under label zero and is one under label one. It is constant in `X` within
each distribution and hence satisfies the source's `v>=1/3` condition.
The factor `1/4` in `eta=v/4` is the explicit safety margin; it is why this
orientation is not a formal mirror of Theorem O.

The raw masses are

\[
p_{0,j,\sigma}(t_0,y\mid x)
=\frac{1+\Delta t_0y
+\sigma\phi_j(x)(\eta t_0+\gamma y)}4,
\]
\[
p_{1,j,\sigma}(t_0,y\mid x)
=\frac{1+\Delta t_0y+\sigma\phi_j(x)\gamma y}{4}.
\tag{P.3}
\]

They have the same `TY` moment because

\[
\beta_0+\pi_0\mu=\eta\gamma=\Delta
=\beta_1+\pi_1\mu.
\tag{P.4}
\]

Their target separation is `Delta`.

## Budget membership

The propensity target class is within `eta<=v<=b` of the singleton `G_pi`,
which has zero localized complexity. Thus
`F_pi in H_n(b,t)` for every unused `t>=0`.

The outcome class is exactly its finite black-box class. Its approximation
error is zero. Repeating the full pairwise-difference calculation with
amplitude `gamma=r/64` and `log(2p)<=9nr^2` gives, for every `ell>=r`,

\[
\frac{\mathcal R_{n,\nu_1}(\ell;\partial G_\mu)}{3\ell}
\le\frac{2(1/64)\sqrt{18}}3r<r=s.
\]

Therefore `F_mu in H_n(a,s)` for every unused `a>=0`.

## First second-moment derivation: centered channel

For label zero the centered coefficient pair is `(eta,gamma)`; for label one
it is `(0,gamma)`. The master kernel gives

\[
K_0=\frac{\eta^2+\gamma^2-2\Delta\eta\gamma}{1-\Delta^2}
\le r^2/8,
\]
\[
K_1=\frac{\gamma^2}{1-\Delta^2}\le r^2/8.
\tag{P.5}
\]

The conservative constant follows from `eta<=r/4`, `gamma=r/64`, and
`Delta<=1/256`.

## Second derivation: raw-mass Gram blocks

Directly multiplying each of the two mass tables (P.3) against the common
reference mass produces respectively the diagonal kernels in (P.5).
Orthogonality makes all distinct-coordinate Gram entries one. Tensorizing the
two-sign diagonal blocks and averaging all latent pairs gives

\[
\chi^2(M_z^N,Q_\Delta^N)
=\frac{\{(1+K_z)^N+(1-K_z)^N\}/2-1}{p}.
\tag{P.6}
\]

This direct finite-Gram calculation is independent of the centered-channel
likelihood-ratio expansion. Exact enumeration matched (P.6) for both labels.

## Testing lower bound

Equations (P.5)--(P.6) and `p>=e^{4Nr^2}` yield

\[
\chi^2(M_z^N,Q^N)\le e^{-3Nr^2},\qquad z=0,1.
\]

For `Nr^2>=8`, the induced total-variation bound is below `1/2`; hence

\[
m\ge\Delta/8=\frac{vs}{2048}.
\tag{P.7}
\]

## Parametric-dominant and small-sample branches

If `n>=16` and `s^2<q`, then `s(b wedge s)<=s^2<q`; if `n<16`, then this
term is at most one and `q>=1/4`. The source parametric lower bound covers
both cases with a universal constant. Together with (P.7), this proves
(P.1).

## Boundary and non-symmetry audit

At `s=0` or `b=0` the claimed cross term vanishes. The construction never
divides by `s` or `b`. The `eta=v/4` contraction, the different residual
variances under the two labels, and the two different kernels in (P.5) are
independent obligations absent from Theorem O.

## Verdict

`ORIENTATION P PROVED`.

