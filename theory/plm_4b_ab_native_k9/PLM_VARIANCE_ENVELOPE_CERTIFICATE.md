# PLM, Equal-Variance, and Envelope Certificate

## Conditional means

The treatment certificate gives `E[T|X]=pi_l(X)` and
`u=T-pi_l(X)` with `E[u|X]=0`, `E[u^2|X]=v0` for both labels.

By construction,

`E[Y|X,T]=beta_l T+mu_l(X)`.

Thus `epsilon=Y-beta_l T-mu_l(X)` has
`E[epsilon|X,T]=0`.  This verifies the native PLM rather than merely matching
two unconditional moments.

## Explicit uniform bounds

The frozen constants imply

`eta<=m/4<=v0/(16B0)`, `gamma<=1/512`,

`eta^2/v0 < 1/256`,

`Delta=2eta gamma/v0 <=1/(4096B0)`,

`kappa=gamma(1+2eta^2/v0)<=129 gamma/128<=129/65536`.

Since `L<B0`,

`Delta L+kappa <1/4096+129/65536=145/65536<1`.

Consequently all conditional Bernoulli probabilities are strictly between
zero and one because

`|beta_0 tau+mu_0|=gamma<A`,

`|beta_1 tau+mu_1|<=Delta L+kappa<1<A` (`A=B0/2>=3/2`).

The authoritative envelopes hold:

- `|T|<=L<B0`, `|u|<=L+eta<L+m<B0`;
- `|Y|=A<=B0`, `|pi_l|=eta<B0`, `|mu_l|<=kappa<B0`;
- `|beta_l|<=Delta<B0`;
- `|epsilon|<=A+|beta_l T+mu_l|<B0/2+1<B0`, since `B0>=3`.

No strict-interior margin beyond `0<v_-<B0^2` is used.  As either boundary is
approached, the rho-dependent constant may vanish; the theorem is pointwise
in fixed `rho`, not uniform over the open stratum.
