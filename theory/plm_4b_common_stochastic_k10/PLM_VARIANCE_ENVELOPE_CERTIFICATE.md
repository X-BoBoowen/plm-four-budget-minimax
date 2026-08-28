# PLM, Exact Variance, and Envelope Certificate

## Conditional mean

For either label, the response-sign definition gives exactly

`E[Y|X,T=u]=A E[R|X,T=u]=beta_l u+mu_l(X)`.

Consequently, for

`epsilon=Y-beta_l T-mu_l(X)`,

`E[epsilon|X,T]=0`.  Together with the treatment-channel calculation,

`E[T|X]=pi_l(X)` and `Var(T-pi_l(X)|X)=v=v_-`

for both labels.  This is the native PLM interface and exact common variance.

## Strict positivity of outcome atoms

For label 0, `|mu_0|=eta<=1/256<A`.  For label 1,

`Delta <= gamma eta/v <=1/(4096B0)`

and, since `L<B0`,

`|Delta u|<=Delta L<1/4096<A`.

Thus `|(beta_l u+mu_l)/A|<1` for every atom, so every Bernoulli outcome
probability is strictly between zero and one.  Combined with strict treatment
positivity, every raw observation atom is strictly positive.

## Authoritative envelope

The channel certificate gives `|T|<B0` and `|T-pi(X)|<B0`.  Also

`|Y|=A=B0/2`, `|mu_l|<=1/256<B0`, and

`|beta_l|<=1/(4096B0)<B0`.

Finally,

`|epsilon|<=A+max{eta,Delta L}<B0/2+1<B0`

because `B0>=3`.  Therefore all required `T`, treatment residual, `Y`,
`beta`, `mu`, and outcome residual envelopes hold with the original `B0`.

Nothing in this verification imposes a quantitative separation of `v_-`
from either zero or `B0^2`; the resulting theorem constant may, and does,
degenerate when the fixed tuple approaches those boundaries.
