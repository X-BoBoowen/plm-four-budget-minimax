# Full Proof of the Frozen Core Theorem

## Theorem

For every integer `n>=4^16`, let `rho=n^-1/16`. In the source experiment of Appendix A.1,

\[
m\bigl(n,(\rho,0),(0,\rho)\bigr)\ge\rho^2/512.
\]

The estimator may be any measurable function of all `2n` observations, the complete public class descriptions and the four budgets.

## Proof

Set `N=2n`, `alpha=1/64`, `gamma=alpha rho`, `Delta=gamma rho`, and `p=ceil(exp(4N rho^2))`. Because `n>=4^16`, `rho<=1/4`.

### Step 1: one public admissible class pair

Choose `p` nonconstant dyadic Walsh characters `phi_j` on `[0,1]` and define

\[
G_\mu=\{0\},\quad
F_\mu=\{0\}\cup\{\sigma\rho\phi_j\},
\quad F_\pi=G_\pi=\{\sigma\gamma\phi_j\},
\]

where each brace with `phi_j` ranges over `j in [p]` and `sigma in {-1,1}`. Each Walsh character has mean zero, square one, and pairwise `L2` inner product zero.

The outcome approximation radius is exactly `rho`, and the singleton difference class has zero localized Rademacher complexity under the source's continuous zero-boundary convention. Hence `F_mu in H_n(rho,0)`.

The propensity approximation radius is zero. To verify its stochastic budget, let `Z_j=n^-1 sum_i R_i phi_j(X_i)`. Conditional on the covariates, the standard exponential-moment calculation gives

\[
E_R\max_j|Z_j|\le\sqrt{2\log(2p)/n}.
\]

The full difference class has empirical supremum at most `2gamma max_j|Z_j|`, and every difference has norm at most `2gamma<rho`; thus this bound applies at every `r>=rho`. Since

\[
\log(2p)\le8n\rho^2+\log4\le9n\rho^2,
\]

\[
\sup_{r\ge\rho}
\frac{\mathcal R_{n,\nu_1}(r;\partial G_\pi)}{3r}
\le\frac{2\alpha\sqrt{18}}3\rho<\rho.
\]

Therefore `F_pi in H_n(0,rho)`. This calculation uses all pairwise differences and the ceiling in the correct direction.

### Step 2: a legal common-family fuzzy experiment

For each `(j,sigma)`, let `pi(x)=sigma gamma phi_j(x)` and draw

\[
P(T=t\mid X=x)=\frac{1+t\pi(x)}2,
\quad
P(Y=y\mid X=x,T=t)=\frac{1+y\{\beta t+\mu(x)\}}2.
\]

Under label zero take `(beta,mu)=(0,sigma rho phi_j)`; under label one take `(beta,mu)=(Delta,0)`. All displayed numbers are nonnegative and each conditional mass sums to one because `gamma<1`, `rho<=1/4`, and `Delta<=1/1024`.

Define `u=T-pi(X)` and `epsilon_Y=Y-beta T-mu(X)`. The conditional definitions imply

\[
E[u\mid X]=0,
\quad E[u^2\mid X]=1-\pi(X)^2=1-\gamma^2=:v\ge1/3,
\]

\[
E[\varepsilon_Y\mid X,T]=0.
\]

The variance is constant because `phi_j^2=1`. Also `T,Y` are binary, `|beta|,|v|<=1`, and both nuisances have sup norm at most `rho`; all source bounds hold. Thus every one of the `4p` label/components lies in the same nonempty `P(F_mu,F_pi)`.

Multiplying the binary conditional laws yields

\[
p_{z,j,\sigma}(t,y\mid x)
=\frac14[1+\Delta ty+\sigma\phi_j(x)(\gamma t+b_z y)],
\]

where `b_0=rho` and `b_1=Delta gamma`. The common `ty` coefficient follows from the exact identity

\[
\beta_0+\pi\mu_0=\gamma\rho=\Delta
=\beta_1+\pi\mu_1.
\]

Every null target is zero and every alternative target is `Delta=rho^2/64`.

### Step 3: exact two-mixture second moment

Let the two priors be uniform on the same `2p` latent coordinate/sign pairs, chosen once for all `N` observations, and set

\[
Q_\Delta(dx,t,y)=\nu_1(dx)(1+\Delta ty)/4.
\]

The component likelihood ratio is

\[
1+\sigma\phi_j(x)\frac{\gamma t+b_z y}{1+\Delta ty}.
\]

Direct four-cell summation gives the centered-channel kernel

\[
K(b,b')=\frac{\gamma^2+bb'-\Delta\gamma(b+b')}{1-\Delta^2}.
\]

Therefore `K_0<=2rho^2` and `K_1=gamma^2` exactly. Walsh orthogonality gives a one-sample component-pair inner product of

\[
1+\sigma\sigma'K_z\mathbf1\{j=j'\}.
\]

Tensorizing and averaging all `4p^2` latent pairs yields

\[
\chi^2(M_z^N,Q_\Delta^{\otimes N})
=\frac{\{(1+K_z)^N+(1-K_z)^N\}/2-1}{p}.
\]

An independent direct-mass Gram derivation is recorded in `INDEPENDENT_DERIVATION.md`. Since `p>=exp(4N rho^2)`,

\[
\chi^2(M_0^N,Q^N)\le e^{-2N\rho^2},
\qquad
\chi^2(M_1^N,Q^N)\le e^{-3N\rho^2}.
\]

Hence

\[
TV(M_0^N,M_1^N)
\le\tfrac12e^{-N\rho^2}+\tfrac12e^{-3N\rho^2/2}<1/2.
\]

The strict inequality holds here because `N rho^2=2n^{7/8}` is much larger than one.

### Step 4: expected absolute-risk testing reduction

For an arbitrary estimator, test the label by `psi=1{hat beta>=Delta/2}`. A testing error under either label forces absolute estimation error at least `Delta/2`. Thus the equal-prior Bayes risk is at least

\[
\frac\Delta4(1-TV(M_0^N,M_1^N))
\ge\frac\Delta8=\frac{\rho^2}{512}.
\]

The supremum over distributions in the chosen common `P(F_mu,F_pi)` dominates the finite Bayes average. The bound holds for every public-class-aware estimator, so it survives the estimator infimum. Finally, the outer supremum over admissible class pairs may choose this pair. This proves the theorem. \(\square\)

## Proof boundary

The proof establishes only the frozen asymmetric face. It invokes no computation restriction, hidden class, anchored nuisance estimate, mirror construction, or second packing.
