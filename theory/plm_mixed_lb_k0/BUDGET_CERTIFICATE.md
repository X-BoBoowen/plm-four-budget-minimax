# Four-Budget Membership Certificate

Status: `CERTIFIED FOR ALL SUFFICIENTLY LARGE n`.

All classes below are the single common public classes in `FINITE_CLASSES.md`. Write `rho=n^-1/16`, `gamma=rho/64`, `N=2n`, and `p=ceil(exp(4N rho^2))`.

## B1: `F_mu` common/public — PASS

\[
F_\mu=\{0\}\cup\{\sigma\rho\phi_j:j\in[p],\sigma=\pm1\}
\]

is fixed before the latent index and label. Every null and alternative outcome function belongs to it.

## B2: `G_mu={0}` — PASS

The same singleton is supplied under both labels. It discloses no component-specific direction.

## B3: outcome approximation radius at most `rho` — PASS

For every `mu in F_mu`,

\[
\inf_{g\in G_\mu}\|\mu-g\|_2=\|\mu\|_2\le\rho.
\]

The radius is an upper budget, and the null boundary functions attain it.

## B4: outcome stochastic critical radius zero — PASS

`partial G_mu={0}`. Its localized population Rademacher complexity is identically zero. Hence the ratio in the `H_n` definition is zero for every positive localization radius, with continuous value zero at the zero-radius boundary used by Appendix A.1. Thus `F_mu in H_n(rho,0)`.

## B5: `F_pi=G_pi` common/public — PASS

\[
F_\pi=G_\pi
=\{\sigma\gamma\phi_j:j\in[p],\sigma=\pm1\}
\]

is fixed and supplied to the estimator under both labels.

## B6: propensity approximation radius zero — PASS

Because `F_pi=G_pi`,

\[
\sup_{\pi\in F_\pi}\inf_{g\in G_\pi}\|\pi-g\|_2=0.
\]

## B7: propensity critical-radius condition at most `rho` — PASS

Let

\[
Z_j=\frac1n\sum_{i=1}^n R_i\phi_j(X_i).
\]

Each `Z_j` is centered `1/sqrt(n)`-subgaussian, so the standard finite-maximum calculation gives

\[
\mathbb E\max_{j\le p}|Z_j|
\le\sqrt{\frac{2\log(2p)}n}.
\]

For every `r>=rho`, all elements of `partial G_pi` are localized because

\[
\sup_{g,g'\in G_\pi}\|g-g'\|_2\le2\gamma=\rho/32\le r.
\]

Consequently,

\[
\mathcal R_{n,\nu_1}(r;\partial G_\pi)
\le2\gamma\sqrt{\frac{2\log(2p)}n}.
\]

For all sufficiently large `n`, `log(2p)<=9n rho^2`; hence

\[
\sup_{r\ge\rho}
\frac{\mathcal R_{n,\nu_1}(r;\partial G_\pi)}{3r}
\le \frac{2\alpha\sqrt{18}}3\rho
<\rho
\]

because `alpha=1/64`. This is derived directly from the localized definition. The actual critical radius may be strictly smaller than `rho`; the frozen coordinate is an upper budget, so strictness is legal.

## B8: uniform boundedness — PASS

For `rho<=1/4`,

\[
\|\mu\|_\infty\le\rho,qquad
\|\pi\|_\infty=\gamma,qquad
|T|=|Y|=1,qquad
|\beta|\le\Delta,qquad |v|\le1.
\]

All are below the source bound `3`. The binary probabilities are nonnegative because `|pi|<1` and `|beta T+mu|<=Delta+rho<1`.

## B9: PLM moment conditions — PASS

With `u=T-pi(X)` and `epsilon_Y=Y-beta T-mu(X)`,

\[
\mathbb E[u\mid X]=0,
\qquad
\mathbb E[u^2\mid X]=1-\pi(X)^2=1-\gamma^2=:v\ge1/3,
\]

and `E[epsilon_Y|X,T]=0`. The treatment-residual variance is constant because every Walsh function has square one.

## B10: nonempty `P(F_mu,F_pi)` — PASS

Every one of the `4p` frozen null/alternative components is a valid bounded PLM distribution in the same `P(F_mu,F_pi)`. Therefore the class pair and distribution family are nonempty.

## Ledger verdict

All B1--B10 obligations pass. Approximation and stochastic coordinates are treated as source-defined upper guarantees, not as realized or necessarily minimal errors.
