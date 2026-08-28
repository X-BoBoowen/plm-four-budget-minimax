# Outcome-Approximation x Propensity-Stochastic Lower Bound

## Theorem O

There is a universal constant `c_O>0` such that, for every integer `n>=1`
and every `(a,s,b,t) in [0,1]^4`, the frozen minimax risk satisfies

\[
m(n,(a,s),(b,t))\ge c_O\,t(a\wedge t).
\tag{O.1}
\]

The constant is independent of all four budgets. This theorem includes the
validated P1 face `a=t=rho`, `s=b=0`, but is not inferred from that face.

## Nonparametric construction

Assume first `n>=16` and `t^2>=q=n^{-1/2}`. Set

\[
r=t,\quad u=a\wedge t,\quad \gamma=r/64,\quad
\Delta=\gamma u,\quad N=2n,\quad
p=\lceil e^{4Nr^2}\rceil.
\]

Choose `p` Walsh characters and the public classes

\[
G_\mu=\{0\},\qquad
F_\mu=\{0\}\cup\{\sigma u\phi_j\},
\]
\[
F_\pi=G_\pi=\{\sigma\gamma\phi_j\}.
\tag{O.2}
\]

For both labels take `pi=sigma gamma phi_j`. Label zero has
`(beta,mu)=(0,sigma u phi_j)`; label one has
`(beta,mu)=(Delta,0)`.

## PLM and observational certificates

The conditional laws are

\[
P(T=t_0\mid X=x)=\frac{1+t_0\pi(x)}2,
\]
\[
P(Y=y\mid X=x,T=t_0)
=\frac{1+y\{\beta t_0+\mu(x)\}}2.
\]

They are nonnegative: label zero factors into two valid binary conditionals
because `u<=1` and `gamma<=1/64`; label one has
`|Delta|<=1/64`. Moreover

\[
E[(T-\pi(X))^2\mid X]=1-\gamma^2\ge1/3
\]

is constant, and the conditional outcome residual has mean zero. Thus all
components are legal members of one source class pair.

Multiplication gives the exact raw masses

\[
p_{z,j,\sigma}(t_0,y\mid x)
=\frac{1+\Delta t_0y+\sigma\phi_j(x)(\gamma t_0+d_zy)}4,
\]

where `d_0=u` and `d_1=Delta gamma`. The common observed `t_0y`
coefficient follows from

\[
\beta_0+\pi\mu_0=\gamma u=\Delta
=\beta_1+\pi\mu_1.
\tag{O.3}
\]

Hence both fuzzy hypotheses share the reference channel while their targets
are separated by `Delta`.

## Budget membership

The singleton `G_mu` has zero localized complexity, and every truth in
`F_mu` lies within `u<=a` of it. Therefore
`F_mu in H_n(a,s)` for every unused `s>=0`.

The propensity approximation error is zero. Conditional on the covariates,
if `Z_j=n^{-1} sum_i R_i phi_j(X_i)`, then

\[
E_R\max_j|Z_j|\le\sqrt{2\log(2p)/n}.
\]

All pairwise differences in `G_pi` give localized complexity at most

\[
2\gamma\sqrt{2\log(2p)/n}.
\]

Here `nr^2>=sqrt(n)>=4` and
`log(2p)<=9nr^2`. Since every difference has norm at most
`2gamma<r`, for every localization radius `ell>=r`,

\[
\frac{\mathcal R_{n,\nu_1}(\ell;\partial G_\pi)}{3\ell}
\le \frac{2(1/64)\sqrt{18}}3r<r=t.
\]

Thus `F_pi in H_n(b,t)` for every unused `b>=0`.

## First second-moment derivation: centered channel

The master channel formula with `(c,d)=(gamma,d_z)` gives

\[
K_0=\frac{\gamma^2+u^2-2\gamma^2u^2}{1-\gamma^2u^2}
\le2r^2,
\]
\[
K_1=\frac{\gamma^2+\Delta^2\gamma^2
-2\Delta^2\gamma^2}{1-\Delta^2}=\gamma^2.
\tag{O.4}
\]

The second equality is an exact cancellation, not an inequality.

## Second derivation: raw-mass Gram blocks

Starting instead with the displayed raw masses, direct four-cell
multiplication against `(1+Delta t_0y)/4` gives a diagonal-coordinate Gram
entry `1+sigma sigma' K_z` and an off-coordinate entry one. Its two-sign
diagonal block after `N` observations has entries `(1+K_z)^N` and
`(1-K_z)^N`. Averaging the `4p^2` latent pairs therefore gives independently

\[
\chi^2(M_z^N,Q_\Delta^N)
=\frac{\{(1+K_z)^N+(1-K_z)^N\}/2-1}{p}.
\tag{O.5}
\]

The exact rational checker constructed every mass and all `4p^2` entries on
a two-character Walsh design and matched (O.5); that check is not used as a
proof.

## Testing lower bound

By `p>=e^{4Nr^2}` and (O.4),

\[
\chi^2(M_0^N,Q^N)\le e^{-2Nr^2},\qquad
\chi^2(M_1^N,Q^N)\le e^{-3Nr^2}.
\]

Since `Nr^2>=2sqrt(n)>=8`, the triangle bound through `Q` is strictly below
`1/2`. The testing reduction yields

\[
m\ge\Delta/8=\frac{u t}{512}.
\tag{O.6}
\]

## Parametric-dominant and small-sample branches

The source lower bound supplies `m>=c_q q` with universal `c_q>0`.
If `n>=16` but `t^2<q`, then `t(a wedge t)<=t^2<q`. If `n<16`, then
`q>=1/4` and `t(a wedge t)<=1<=4q`. Combining these branches with (O.6)
proves (O.1) using a single universal constant.

## Boundary audit

If `t=0` or `a=0`, the target term is zero and the theorem is immediate.
No lower bound divides by a budget. The construction uses no truth oracle,
shared unknown nuisance realization, computational restriction, or extra
assumption beyond a legal adversarial subclass of the frozen model.

## Verdict

`ORIENTATION O PROVED`.

