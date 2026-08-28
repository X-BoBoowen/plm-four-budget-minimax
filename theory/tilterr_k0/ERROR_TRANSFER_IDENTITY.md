# Exact density, score, and error transfer

## Theorem 1 — correct Gaussian-tilt identity (`EXACT PROOF`)

For every allowed `p,v,sigma` and every `x in R^d`,

`q_{v,sigma}(x)
 = exp(sigma^2||v||^2/(2t^2)) Z_v^{-1}
   exp(<v,x>/t) p_sigma(x+a v)`.

Consequently,

`s_sigma^{q_v}(x)=v/t+s_sigma^p(x+a v)`.

### Proof

Let `phi_sigma` be the `N(0,sigma^2 I_d)` density.  Directly,

`q_{v,sigma}(x)=Z_v^{-1} int exp(<v,z>) phi_sigma(x-tz) p(dz)`.

The completed square is exact:

`<v,z>-||x-tz||^2/(2sigma^2)
 = <v,x>/t-||x+a v-tz||^2/(2sigma^2)
   +sigma^2||v||^2/(2t^2)`.

Here `a/sigma^2=1/t` and `at/sigma^2=1`, which audit both the sign and
translation.  Integrating in `z` proves the density formula.  Taking `grad_x`
proves the score formula.  No density of the clean `p` was assumed.

## Theorem 2 — translated target law (`EXACT PROOF`)

If `X~q_{v,sigma}` and `Y=X+a v`, then `Y~tilde p_{sigma,v}` with

`d tilde p_{sigma,v}/d p_sigma (y)
 = L_{sigma,v}(y)
 = exp(<v,y>/t)/M_sigma(v/t)`,

where `M_sigma(theta)=E_{p_sigma} exp(<theta,Z>)`.  Moreover,

`M_sigma(v/t)=Z_v exp(sigma^2||v||^2/(2t^2))`.

### Proof

Translate the density in Theorem 1:

`q_{v,sigma}(y-a v)/p_sigma(y)
 = Z_v^{-1} exp(<v,y>/t-sigma^2||v||^2/(2t^2))`.

Independence of `X_0` and `G` gives

`M_sigma(v/t)
 = E exp(<v,X_0>+sigma<v,G>/t)
 = Z_v exp(sigma^2||v||^2/(2t^2))`.

The displayed Radon--Nikodym derivative follows and integrates to one.

## Corollary 3 — approximate error under the source-correct map (`EXACT PROOF`)

For the source-correct transform,

`hat s_correct(x)-s_sigma^{q_v}(x)=e_sigma(x+a v)`,

and therefore

`E_{X~q_{v,sigma}} ||hat s_correct(X)-s_sigma^{q_v}(X)||^2
 = E_{Y~tilde p_{sigma,v}} ||e_sigma(Y)||^2`.

This is exactly the transfer identity requested by the prompt after replacing
the prompt's false coefficient by the source coefficient.  It is not a valid
theorem about the frozen transform.

## Corollary 4 — frozen transform has deterministic bias (`EXACT PROOF`)

For the actual target score,

`hat s_frozen(x)-s_sigma^{q_v}(x)=e_sigma(x+a v)-a v`.

In particular, if the base oracle is exact (`e_sigma=0`), then

`E_{q_{v,sigma}}||hat s_frozen-s_sigma^{q_v}||^2
 = a^2||v||^2`.

Thus the prompt's asserted pure-error equality is false for every
`sigma in (0,1)` and `v!=0`.  A comparison between two formulas both using
`t v` would cancel `e_sigma`, but neither formula would be the target score;
that comparison cannot justify sampling from `q_v`.

## Constant and endpoint audit

- `v=0`: both coefficients vanish, `L=1`, and all translated laws equal the
  base marginal.
- `sigma downarrow 0`: `t->1`, `a->0`, and both coefficients agree in the
  limit.  This does not repair any positive-noise query.
- `sigma uparrow 1`: `a||v||` and the correct constant `||v||/t` diverge for
  nonzero `v`; the frozen coefficient tends to zero.
- `p=delta_0`: the exact target equals the base, and the cancellation
  `v/t-(x+a v)/sigma^2=-x/sigma^2` provides an independent constant check.

