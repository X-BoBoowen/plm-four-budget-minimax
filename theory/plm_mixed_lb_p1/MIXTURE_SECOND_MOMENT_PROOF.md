# Mixture Second-Moment Proof: Likelihood-Ratio Route

## Reference law and component masses

Let

\[
Q_\Delta(dx,t,y)=\nu_1(dx)\frac{1+\Delta ty}{4}.
\]

It is a probability law with positive mass because `0<Delta<1`. Direct multiplication of the frozen binary conditionals gives the component joint mass

\[
p_{z,j,\sigma}(t,y\mid x)
=\frac14\left[1+\Delta ty
+\sigma\phi_j(x)\{\gamma t+b_z y\}\right],
\]

where `b_0=rho` and `b_1=Delta gamma`. Therefore

\[
L_{z,j,\sigma}
:=\frac{dP_{z,j,\sigma}}{dQ_\Delta}
=1+\sigma\phi_j(X)h_{b_z}(T,Y),
\quad
h_b(t,y)=\frac{\gamma t+by}{1+\Delta ty}.
\]

The linear term integrates to zero: after cancelling the denominator against the reference mass, the sum of `gamma t+by` over the four binary pairs is zero.

## Exact channel kernel

For arbitrary `b,b'`, split the four pairs according to `w=ty`. If `w=1`, then `y=t`; if `w=-1`, then `y=-t`. Thus

\[
K(b,b'):=E_Q[h_bh_{b'}]
=\frac12\left[
\frac{(\gamma+b)(\gamma+b')}{1+\Delta}
+\frac{(\gamma-b)(\gamma-b')}{1-\Delta}
\right].
\]

Putting the two terms over the common denominator gives the exact identity

\[
K(b,b')
=\frac{\gamma^2+bb'-\Delta\gamma(b+b')}{1-\Delta^2}.
\]

There is no series expansion. For `K_z=K(b_z,b_z)`,

\[
K_0=\frac{\gamma^2+\rho^2-2\Delta\gamma\rho}{1-\Delta^2}
\le2\rho^2
\]

when `rho<=1/4`. For the alternative, `b_1=Delta gamma`, so the numerator is `gamma^2(1-Delta^2)` and

\[
K_1=\gamma^2=\alpha^2\rho^2
\]

exactly.

## Pairwise component inner products

The cross terms linear in one centered channel vanish. Walsh orthonormality then gives

\[
E_Q[L_{z,j,\sigma}L_{z,j',\sigma'}]
=1+\sigma\sigma'K_z\mathbf1\{j=j'\}.
\]

For `N` i.i.d. observations, tensorization raises this quantity to the `N`th power.

## Enumeration of every latent pair

With uniform weights `1/(2p)`,

\[
1+\chi^2(M_z^N,Q_\Delta^{\otimes N})
=\frac1{4p^2}
\sum_{j,j'=1}^p\sum_{\sigma,\sigma'=\pm1}
\left(1+\sigma\sigma'K_z\mathbf1\{j=j'\}\right)^N.
\]

There are `4p(p-1)` off-diagonal coordinate/sign pairs, each contributing one. For each of the `p` diagonal coordinates, two sign pairs are equal and two are opposite. Hence

\[
1+\chi^2
=\frac{p-1}{p}
+\frac{(1+K_z)^N+(1-K_z)^N}{2p},
\]

and therefore

\[
\boxed{\quad
\chi^2(M_z^N,Q_\Delta^{\otimes N})
=\frac{\{(1+K_z)^N+(1-K_z)^N\}/2-1}{p}.
\quad}
\]

This calculation explicitly contains the normalization subtraction, all `4p^2` coordinate/sign pairs, and every mixture cross term.

## Analytic bound and total variation

For `0<=K<1`, both binomial terms are nonnegative and

\[
\frac{(1+K)^N+(1-K)^N}{2}\le e^{NK}.
\]

Because `p=ceil(e^{4N rho^2})>=e^{4N rho^2}`,

\[
\chi^2(M_0^N,Q^N)\le e^{-2N\rho^2},
\qquad
\chi^2(M_1^N,Q^N)
\le e^{-(4-\alpha^2)N\rho^2}
\le e^{-3N\rho^2}.
\]

The ceiling can only enlarge `p`, so it strengthens these upper bounds. With total variation normalized as half the `L1` distance,

\[
TV(P,Q)\le\frac12\sqrt{\chi^2(P,Q)}.
\]

The triangle inequality yields

\[
TV(M_0^N,M_1^N)
\le\frac12e^{-N\rho^2}
+\frac12e^{-3N\rho^2/2}.
\]

On the Core sequence, `N rho^2=2n^{7/8}`. The displayed bound is already below `1/2` whenever `N rho^2>=1`, and hence certainly for every `n>=4^16`.

## Dangerous-term audit

There is no omitted `N rho^4` channel term: both labels have the same exact coefficient `beta+pi mu=Delta` multiplying `ty`. The remaining diagonal exponent is `O(N rho^2)` and is divided by the same construction's `p>=e^{4N rho^2}`. Suppression is exact and does not depend on a Taylor remainder.
