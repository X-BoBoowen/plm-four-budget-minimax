# Null and Alternative Fuzzy Mixtures

Status: `EXACT FINITE MIXTURES`.

## Priors

Both priors are uniform on `[p] x {-1,+1}`:

\[
\Pi_z(j,\sigma)=\frac1{2p},\qquad z\in\{0,1\}.
\]

For every null component, `beta=0`; for every alternative component, `beta=Delta=alpha rho^2`. The propensity component is identical under the two labels. The outcome component is `sigma rho phi_j` under the null and `0` under the alternative.

Let

\[
M_z^{N}=\frac1{2p}\sum_{j=1}^p\sum_{\sigma=\pm1}
P_{z,j,\sigma}^{\otimes N},\qquad N=2n.
\]

The tensor power is taken before mixing: one latent `(j,sigma)` governs all observations.

## Componentwise target separation

\[
|\beta_1-\beta_0|=\Delta=\frac1{64}\rho^2
\]

for every pair of mixture components. The separation is not a prior-mean effect.

## Shared one-sample reference

Define

\[
Q_\Delta(dx,t,y)=\nu_1(dx)\frac{1+\Delta ty}{4}.
\]

For `b_0=rho` and `b_1=Delta gamma`, each component satisfies

\[
\frac{dP_{z,j,\sigma}}{dQ_\Delta}(x,t,y)
=1+\sigma\phi_j(x)
\frac{\gamma t+b_z y}{1+\Delta ty}.
\]

## Exact first-order matching

For a component,

\[
\mathbb E[T\mid X]=\sigma\gamma\phi_j,
\]

\[
\mathbb E[Y\mid X]
=\begin{cases}
\sigma\rho\phi_j,&z=0,\\
\sigma\Delta\gamma\phi_j,&z=1,
\end{cases}
\]

while

\[
\mathbb E[TY\mid X]=\Delta
\]

under both labels. Averaging the latent sign cancels the conditional `T` and `Y` means, so the one-observation mixture under either prior is exactly `Q_Delta`. Distinguishability can arise only from dependence induced by reuse of the latent index across observations.

## Same-experiment certificate

Both priors are supported inside the same `P(F_mu,F_pi)`, with the same covariate law, residual grammar, class access, budgets, mixture support size, and weights. No class-description side channel distinguishes the labels.
