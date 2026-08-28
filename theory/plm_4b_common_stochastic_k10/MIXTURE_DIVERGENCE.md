# Mixture Divergence

For each label `l`, put the uniform prior on the same `2p` coordinate/sign
choices and denote the `N`-sample mixture by `bar P_l^N`.  Tensorization raises
each one-observation Gram entry to the `N`th power.  Among the `(2p)^2`
ordered pairs there are `2p` same-sign diagonal pairs, `2p` opposite-sign
same-coordinate pairs, and `4p^2-4p` off-coordinate pairs.  Hence

`chi^2(bar P_l^N,Q^N)`

`=[{(1+K_l)^N+(1-K_l)^N}/2-1]/p`.

This is an equality, not a Poissonization or asymptotic approximation.

For `0<=K_l<1`, the numerator is at most `exp(NK_l)`.  Since
`p>=exp(64Nw^2)` and both frozen kernel bounds imply `K_l<=w^2/9`,

`chi^2(bar P_l^N,Q^N)`

`<=exp[-(64-1/9)Nw^2]`.

On the nonparametric branch,

`Nw^2=2nw^2>=2sqrt(n)>=8`,

so each chi-square is strictly below `exp(-511)`.  Therefore

`TV(bar P_l^N,Q^N)<=1/2 sqrt(chi^2)<(1/2)exp(-511/2)`

and the triangle inequality gives

`TV(bar P_0^N,bar P_1^N)<exp(-511/2)<1/4`.

The frozen exponent `64` is thus more than sufficient.  It was not enlarged
after observing any calculation.  The public-dictionary maximum-likelihood
attack is one measurable test among those controlled by this TV bound.
