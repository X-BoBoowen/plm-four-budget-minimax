# Public-Class Budget-Membership Proof

## Proposition

For every integer `n>=4^16`, the frozen classes satisfy

\[
F_\mu\in\mathcal H_n(\rho,0),
\qquad F_\pi\in\mathcal H_n(0,\rho).
\]

All inequalities are upper-budget statements. No budget is interpreted as an attained estimation error.

## Outcome class

The public witness is `G_mu={0}`. Every `f in F_mu` is either zero or `sigma rho phi_j`, and `||phi_j||_2=1`; hence

\[
\sup_{f\in F_\mu}\inf_{g\in G_\mu}\|f-g\|_2=\rho.
\]

Moreover `partial G_mu={0}`. For every `r>0`, its localized Rademacher complexity is zero and therefore its ratio to `3r` is zero. By the source's zero-boundary convention recorded in `DEFINITIONS.md`, the continuous value at `r=0` is also zero. Thus the approximation and stochastic inequalities are respectively at most `rho` and `0`.

## Propensity approximation

Because `F_pi=G_pi`, each propensity truth is itself in the public black-box class, so

\[
\sup_{f\in F_\pi}\inf_{g\in G_\pi}\|f-g\|_2=0.
\]

The full difference class is

\[
\partial G_\pi
=\{\gamma(\sigma\phi_j-\sigma'\phi_\ell):
j,\ell\in[p],\ \sigma,\sigma'\in\{-1,1\}\}.
\]

It is not replaced by the original `2p` functions. Nevertheless, every difference has `L2` norm at most `2gamma=rho/32`. Thus for every localization radius `r>=rho`, all of `partial G_pi` is included.

## Conditional finite-maximum calculation

Let

\[
Z_j=n^{-1}\sum_{i=1}^nR_i\phi_j(X_i).
\]

Conditional on `X_1,...,X_n`, the Walsh evaluations are signs. Hoeffding's lemma gives

\[
E_R e^{\lambda Z_j}\le e^{\lambda^2/(2n)},
\qquad
E_R e^{-\lambda Z_j}\le e^{\lambda^2/(2n)}.
\]

Applying the log-sum-exp bound to the `2p` variables `Z_j,-Z_j` yields, still conditionally on `X`,

\[
E_R\max_{j\le p}|Z_j|
\le \frac{\log(2p)}\lambda+\frac{\lambda}{2n}.
\]

Optimizing at `lambda=sqrt(2n log(2p))` and then averaging over `X` gives

\[
E_{X,R}\max_{j\le p}|Z_j|
\le\sqrt{\frac{2\log(2p)}n}.
\]

For any difference in `partial G_pi`, the empirical Rademacher average is at most `2gamma max_j|Z_j|`. Consequently, for every `r>=rho`,

\[
\mathcal R_{n,\nu_1}(r;\partial G_\pi)
\le2\gamma\sqrt{\frac{2\log(2p)}n}.
\]

## Ceiling and uniform-radius audit

Put `A=4N rho^2=8n rho^2`. Since `p=ceil(e^A)<=e^A+1<=2e^A`,

\[
\log(2p)\le A+\log4
\le9n\rho^2
\]

whenever `n rho^2>=log4`; this holds for `n>=4^16`. Hence, uniformly for all `r>=rho`,

\[
\frac{\mathcal R_{n,\nu_1}(r;\partial G_\pi)}{3r}
\le\frac{2\gamma}{3\rho}\sqrt{18\rho^2}
=\frac{2\alpha\sqrt{18}}3\rho
<\rho.
\]

The last inequality is numerical because `alpha=1/64`. This proves the required stochastic upper budget. The possible existence of a smaller intrinsic critical radius is irrelevant to membership in the upper-budget class.

## Public-access and dimensional audit

The public descriptions reveal the entire Walsh dictionary and both finite classes, but not the selected `(j,sigma)`. The minimax infimum grants the estimator these descriptions, so no lower-bound step relies on obscurity of the class. The covariate dimension remains `d=1`; only the number of finite dyadic characters grows. Since `H_n` is indexed by `n`, this `n`-dependent witness is legal.

## Verdict

Both class memberships hold with the exact source quantifiers. The proof covers all pairwise differences, all `r>=rho`, conditional and unconditional Rademacher expectations, and the ceiling direction.
