# Exact Mixture-Divergence Certificate

Status: `EXACT IDENTITIES + CERTIFIED ANALYTIC BOUND`.

Let `N=2n`, `rho=n^-1/16`, `gamma=alpha rho`, `Delta=alpha rho^2`, `alpha=1/64`, and `p=ceil(exp(4N rho^2))`.

## 1. Single-sample likelihood ratios

Under

\[
Q_\Delta(dx,t,y)=\nu_1(dx)\frac{1+\Delta ty}{4},
\]

put

\[
h_b(t,y)=\frac{\gamma t+b y}{1+\Delta ty}.
\]

For `b_0=rho` and `b_1=Delta gamma`,

\[
L_{z,j,\sigma}(x,t,y)
:=\frac{dP_{z,j,\sigma}}{dQ_\Delta}
=1+\sigma\phi_j(x)h_{b_z}(t,y).
\]

The denominator is positive because `Delta<1`. Also `E_Q h_b=0`, so each likelihood ratio integrates to one.

## 2. Exact channel inner product

Writing `w=ty`, direct summation over the four binary pairs gives

\[
K(b,b'):=\mathbb E_{Q_\Delta}[h_bh_{b'}]
=\frac12\left\{
\frac{(\gamma+b)(\gamma+b')}{1+\Delta}
+\frac{(\gamma-b)(\gamma-b')}{1-\Delta}
\right\}
\]

and therefore

\[
K(b,b')
=\frac{\gamma^2+bb'-\Delta\gamma(b+b')}{1-\Delta^2}.
\]

There is no Taylor expansion or remainder.

For each label, define `K_z=K(b_z,b_z)`. Then

\[
K_0
=\frac{\gamma^2+\rho^2-2\Delta\gamma\rho}{1-\Delta^2}
\le2\rho^2
\]

for `rho<=1/4`, while the alternative identity simplifies exactly to

\[
K_1=K(\Delta\gamma,\Delta\gamma)=\gamma^2.
\]

## 3. Diagonal/off-diagonal Walsh interactions

Orthonormality gives

\[
\mathbb E_{Q_\Delta}
[L_{z,j,\sigma}L_{z,j',\sigma'}]
=1+\sigma\sigma'K_z\mathbf1\{j=j'\}.
\]

For `N` independent observations, the corresponding inner product is the `N`th power. Thus `j!=j'` contributes exactly one. When `j=j'`, the two equal-sign pairs contribute `(1+K_z)^N` and the two opposite-sign pairs contribute `(1-K_z)^N`.

## 4. Exact finite-mixture chi-square

Let

\[
H_N(K)=\frac{(1+K)^N+(1-K)^N}{2}.
\]

Exact enumeration of all `4p^2` latent pairs yields

\[
\chi^2(M_z^N,Q_\Delta^{\otimes N})
=\frac{H_N(K_z)-1}{p}.
\]

This expression includes both support-overlap extremes and both sign interactions; no independence between dictionary columns is assumed.

## 5. Certified uniform bound

For `0<=K_z<1`,

\[
H_N(K_z)\le e^{NK_z}.
\]

Since `p>=e^{4N rho^2}`,

\[
\chi^2(M_0^N,Q_\Delta^{\otimes N})
\le e^{-2N\rho^2},
\]

and, because `K_1=alpha^2 rho^2`,

\[
\chi^2(M_1^N,Q_\Delta^{\otimes N})
\le e^{-(4-\alpha^2)N\rho^2}
\le e^{-3N\rho^2}.
\]

Therefore

\[
\operatorname{TV}(M_0^N,M_1^N)
\le\frac12e^{-N\rho^2}
+\frac12e^{-3N\rho^2/2}.
\]

On the Core sequence, `N rho^2=2n^(7/8)`, so the right-hand side tends to zero and is at most `1/2` for all sufficiently large `n`.

## 6. Dangerous-term audit

The apparently dangerous constant term of scale `n rho^4` would arise from different `ty` coefficients. It is absent because both labels have the exact coefficient `Delta`. The remaining component signal has exponent `N K_0=O(N rho^2)`, but the same latent experiment supplies `p>=exp(4N rho^2)` orthogonal positions. Thus the diagonal contribution is exponentially suppressed rather than ignored.

## Verdict

The two fuzzy mixtures are uniformly nonseparable in total variation on the Core sequence. This is an analytic certificate, not a component-wise argument or a numerical non-hit.
