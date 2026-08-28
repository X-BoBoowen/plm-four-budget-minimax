# Frozen Finite PLM Experiment

Status: `EXACT FINITE OBJECT UNDER FROZEN K0 GRAMMAR`.

## Parameters

For sample-size parameter `n`, set

\[
N=2n,\qquad \rho=n^{-1/16},\qquad
\alpha=\frac1{64},\qquad
\gamma=\alpha\rho,\qquad
\Delta=\gamma\rho=\alpha\rho^2,
\]

\[
p=\left\lceil e^{4N\rho^2}\right\rceil,
\qquad d=1,qquad k=1.
\]

Let `phi_1,...,phi_p` be the first `p` nonconstant dyadic Walsh functions on `[0,1]`. They are measurable, take values in `{-1,+1}`, and obey

\[
\mathbb E\phi_j(X)=0,qquad
\mathbb E\phi_j(X)\phi_\ell(X)=\mathbf 1\{j=\ell\}
\]

for `X~Uniform([0,1])`.

## Latent index

Let `J` be uniform on `[p]` and `Sigma` be uniform on `{-1,+1}`, independently. A component fixes `(J,Sigma)=(j,sigma)` for all `N=2n` observations. The component index is not resampled observation by observation.

Define the shared propensity

\[
\pi_{j,\sigma}(x)=\sigma\gamma\phi_j(x).
\]

## Null components

For every `(j,sigma)`,

\[
\beta_0=0,qquad
\mu_{0,j,\sigma}(x)=\sigma\rho\phi_j(x),qquad
\pi=\pi_{j,\sigma}.
\]

## Alternative components

For every `(j,sigma)`,

\[
\beta_1=\Delta,qquad
\mu_{1,j,\sigma}(x)=0,qquad
\pi=\pi_{j,\sigma}.
\]

## Observation law

Under either label `z in {0,1}`, first draw `X~Uniform([0,1])`, then

\[
\Pr(T=t\mid X=x)=\frac{1+t\pi(x)}2,qquad t\in\{-1,+1\},
\]

and

\[
\Pr(Y=y\mid X=x,T=t)
=\frac{1+y\{\beta_z t+\mu_z(x)\}}2,qquad y\in\{-1,+1\}.
\]

For all sufficiently large `n`, `rho<=1/4`, so both displayed conditional probabilities lie strictly in `(0,1)`.

## Exact PLM representation

Set

\[
u=T-\pi(X),\qquad
\varepsilon_Y=Y-\beta_zT-\mu_z(X).
\]

Then

\[
\mathbb E[u\mid X]=0,qquad
\mathbb E[u^2\mid X]=1-\pi(X)^2=1-\gamma^2=:v,
\]

and, by construction,

\[
\mathbb E[\varepsilon_Y\mid X,T]=0.
\]

Because each Walsh function is sign-valued, `v` is the same scalar for every `x`, component, and mixture label. Also `v>=1/3`, `|T|=|Y|=1`, `|beta_z|<=1`, and both nuisances have sup-norm at most `rho`.

## Exact joint mass

Let

\[
b_0=\rho,
\qquad
b_1=\Delta\gamma=\alpha^2\rho^3.
\]

Direct multiplication of the two binary conditional laws gives

\[
p_{z,j,\sigma}(t,y\mid x)
=\frac14\left[1+\Delta ty
+\sigma\phi_j(x)\{\gamma t+b_z y\}\right].
\]

The equality uses

\[
\beta_0+\pi\mu_0=\gamma\rho=\Delta,
\qquad
\beta_1+\pi\mu_1=\Delta.
\]

This common `ty` coefficient is the PLM-preserving cancellation used throughout the kernel.

## Scope

This is one finite statistical experiment. No mirror face, alternative residual grammar, second packing, or component-dependent public class is used.
