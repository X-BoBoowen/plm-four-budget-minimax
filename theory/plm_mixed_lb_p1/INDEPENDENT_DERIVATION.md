# Independent Mixture Derivation: Finite Gram Route

## Purpose and independence boundary

This derivation begins from the explicit finite mass table and computes its Gram matrix directly. It does not reuse the likelihood-ratio expansion or the diagonal-counting algebra in `MIXTURE_SECOND_MOMENT_PROOF.md`; it arrives at the same closed form by a block-matrix calculation.

## Direct one-sample Gram entries

Index a component by `a=(j,sigma)` and write

\[
p_a(x,t,y)=\nu_1(dx)\frac{1+\Delta ty+\sigma\phi_j(x)(\gamma t+b_z y)}4.
\]

Define the finite/integral Gram entry

\[
G_{a,a'}=\int\sum_{t,y}\frac{p_a(x,t,y)p_{a'}(x,t,y)}{q_\Delta(x,t,y)}.
\]

Expanding the two numerators, the two single-Walsh terms sum to zero over `(t,y)`. The product term factors into the Walsh inner product and a four-cell binary sum. Direct evaluation gives

\[
G_{(j,\sigma),(j',\sigma')}
=1+\sigma\sigma'\mathbf1\{j=j'\}
\frac{\gamma^2+b_z^2-2\Delta\gamma b_z}{1-\Delta^2}
=1+\sigma\sigma'K_z\mathbf1\{j=j'\}.
\]

This can also be verified on a dyadic grid by summing the `4m` exact rational masses; the grid characters are exactly orthogonal and no limit is taken.

## Tensor and block structure

Independence of the `N` observations makes the `N`-sample Gram matrix the entrywise power `G^{\circ N}`. Order the `2p` components by coordinate, with the two signs adjacent. Off-diagonal coordinate blocks of `G^{\circ N}` are the `2x2` all-ones matrix. Every diagonal block is

\[
D_N(K_z)=
\begin{pmatrix}
(1+K_z)^N&(1-K_z)^N\\
(1-K_z)^N&(1+K_z)^N
\end{pmatrix}.
\]

The uniform sign vector in each block is the even Fourier mode `(1,1)`. Its block eigenvalue is

\[
\lambda_+(K_z)=(1+K_z)^N+(1-K_z)^N.
\]

The odd mode `(1,-1)` is orthogonal to the uniform prior and contributes nothing. The off-diagonal blocks contribute exactly the uniform baseline.

Let `w=(2p)^{-1}1_{2p}`. Then

\[
1+\chi^2(M_z^N,Q^N)=w^T G^{\circ N}w.
\]

The `p(p-1)` off-diagonal blocks contribute `(p-1)/p`; the `p` diagonal blocks contribute `lambda_+(K_z)/(2p)`. Subtracting one yields

\[
\chi^2(M_z^N,Q^N)
=\frac{\{(1+K_z)^N+(1-K_z)^N\}/2-1}{p}.
\]

## Cross-check disposition

The exact checker independently constructs a finite Walsh grid, forms each mass, sums each Gram entry, raises it to `N`, and enumerates all `4p^2` latent pairs. That program is a transcription check for this finite derivation, not a replacement for it.
