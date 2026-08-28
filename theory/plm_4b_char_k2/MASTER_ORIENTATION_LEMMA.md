# Master Binary-Channel Orientation Lemma

## Scope

This lemma is an internal finite-family device for the frozen Appendix A.1
experiment. It is not an extra assumption on that experiment. Let `N=2n`, let
`phi_1,...,phi_p` be pairwise orthonormal, mean-zero, dyadic Walsh characters,
and choose one latent `(J,Sigma)` uniformly from `[p] x {-1,1}` for the entire
`N`-sample.

For `|Delta|<1`, use the common reference channel

\[
Q_\Delta(t,y\mid x)=\frac{1+\Delta ty}{4}.
\]

For a coefficient pair `(c,d)`, define a centered component by

\[
P_{c,d;j,\sigma}(t,y\mid x)
=\frac{1+\Delta ty+\sigma\phi_j(x)(ct+dy)}4.
\]

The statement below is applied only after nonnegativity and PLM membership are
proved separately for each orientation.

## Exact centered-channel kernel

For two coefficient pairs `(c,d)` and `(c',d')`, direct summation over the four
binary cells gives

\[
K_\Delta((c,d),(c',d'))
=\frac{cc'+dd'-\Delta(cd'+dc')}{1-\Delta^2}.
\tag{1}
\]

Indeed, the component likelihood ratio relative to `Q_Delta` is

\[
1+\sigma\phi_j(x)\frac{ct+dy}{1+\Delta ty},
\]

and the linear terms vanish under `Q_Delta`. Walsh orthogonality therefore
turns the one-observation component-pair inner product into

\[
1+\sigma\sigma'\mathbf 1\{j=j'\}
K_\Delta((c,d),(c',d')).
\tag{2}
\]

## Exact mixture second moment

For a label `z` whose coefficient pair is `(c_z,d_z)`, put
`K_z=K_Delta((c_z,d_z),(c_z,d_z))` and average its components uniformly. Then

\[
\chi^2(M_z^N,Q_\Delta^{\otimes N})
=\frac{H_N(K_z)-1}{p},
\qquad
H_N(k)=\frac{(1+k)^N+(1-k)^N}{2}.
\tag{3}
\]

This follows by tensorizing (2). The `j != j'` pairs contribute one; for each
diagonal coordinate, averaging the two signs retains only the even powers.

## Independent finite-Gram derivation

There is a second route that does not expand the likelihood ratio. Form the
finite/integral Gram matrix

\[
G_{(j,\sigma),(j',\sigma')}
=\int\sum_{t,y}
\frac{p_{j,\sigma}(x,t,y)p_{j',\sigma'}(x,t,y)}
{q_\Delta(x,t,y)}.
\]

Direct multiplication of the raw masses gives (2). After `N` observations the
Gram matrix is the entrywise power `G^{\circ N}`. Every diagonal-coordinate
sign block is

\[
\begin{pmatrix}
(1+K_z)^N&(1-K_z)^N\\
(1-K_z)^N&(1+K_z)^N
\end{pmatrix},
\]

whereas every off-coordinate block is all ones. Evaluating the quadratic form
of the uniform prior and subtracting one gives (3). This is algebraically
independent of the likelihood-ratio route even though both end at the same
finite identity.

## Divergence and testing consequences

For `0<=k<=1`, `H_N(k)<=exp(Nk)`. With
`p=ceil(exp(4Nr^2))`, any label satisfying `K_z<=C_z r^2` has

\[
\chi^2(M_z^N,Q_\Delta^{\otimes N})
\le \exp\{-(4-C_z)Nr^2\}.
\tag{4}
\]

For two labels separated by target value `Delta>0`,

\[
\operatorname{TV}(M_0^N,M_1^N)
\le\tfrac12\sqrt{\chi^2(M_0^N,Q^N)}
 +\tfrac12\sqrt{\chi^2(M_1^N,Q^N)}.
\tag{5}
\]

If the right side is below `1/2`, thresholding any estimate at `Delta/2`
gives the expected-absolute-risk lower bound

\[
\frac{\Delta}{4}(1-\operatorname{TV}(M_0^N,M_1^N))
\ge\frac{\Delta}{8}.
\tag{6}
\]

Equations (1)--(6) contain no asymptotics and no floating-point step.

