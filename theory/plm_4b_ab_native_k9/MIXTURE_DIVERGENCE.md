# Finite-Mixture Divergence

For label `l`, let `P_l,j,sigma` denote one-observation law of `(X,T,Y)` and
let `Q_X tensor Q` be the reference, with `X` uniform.  Put the uniform latent
prior on the finite `2p` pairs and define the `N`-sample fuzzy mixture

`bar P_l^N=(1/(2p)) sum_{j,sigma} P_l,j,sigma^N`.

The product-likelihood inner product for a pair of components is

`(1+G_l)^N`.  G2 supplies exactly `2p` same-sign diagonal pairs with
`G_l=K_l`, `2p` opposite-sign same-coordinate pairs with `G_l=-K_l`, and
`4p(p-1)` off-coordinate ordered pairs with `G_l=0`.  Direct counting yields

`chi^2(bar P_l^N,Q^N)`

`=[(1+K_l)^N+(1-K_l)^N-2]/(2p)`.                         (1)

This is a finite identity; it does not approximate an infinite mixture.

Because `0<=K_l<=S/8<=1/4`,

`chi^2(bar P_l^N,Q^N)<=exp(NK_l)/p`

`<=exp[-(64-1/8)NS]`.                                   (2)

On the frozen nonparametric branch, `S>=n^(-1/2)` and `N=2n`, hence
`NS>=2sqrt(n)>=8`.  Therefore each label satisfies

`chi^2(bar P_l^N,Q^N)<=exp(-511)`.                       (3)

The frozen exponent `64` is thus more than sufficient and was not retuned.
The standard chi-square-to-TV inequality gives

`TV(bar P_l^N,Q^N)<=1/2 exp(-511/2)`.

By the triangle inequality,

`TV(bar P_0^N,bar P_1^N)<=exp(-511/2)<1/4`.              (4)

The exact rational checker evaluates the G1/G2 energies and the exponent
bound; no numerical estimate is used to establish (1)--(4).
