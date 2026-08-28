# Change-of-measure condition numbers

These results concern the source-correct transform diagnosed in
`ERROR_TRANSFER_IDENTITY.md`.  The frozen transform already fails with zero
base error, so none of these statements rescues the frozen target.

Let `theta=v/t`, `L(y)=exp(<theta,y>)/M_sigma(theta)`, and let all norms below
be under `p_sigma` unless stated otherwise.

## Model L2 (`EXACT PROOF`)

For arbitrary measurable vector fields,

`sup_{e != 0}
 E_{tilde p}||e||^2 / E_{p_sigma}||e||^2
 = ess sup_{p_sigma} L`.

This is the exact multiplication-operator norm: apply the standard `L^1`
duality upper bound, then use indicators of sets on which `L` approaches its
essential supremum.

- If `v=0`, the value is exactly `1`.
- If `v!=0` and `sigma>0`, the value is `infinity`.  Gaussian convolution
  makes `p_sigma` equivalent to Lebesgue measure with a positive density, while
  `L(y)` grows without bound along the ray `y=c v`, `c->infinity`.

Therefore no finite `K(C,||v||,sigma)` controls the tilted `L2` error of every
measurable field from base `L2` error.  Bounded clean support does not bound
the Gaussian-tailed likelihood ratio.

The frozen prompt map is even more decisively uncontrolled by a homogeneous
bound: at `eta_sigma=0`, its target error is `a^2||v||^2>0`.

## Model L^{2r} (`EXACT PROOF`)

Fix `r>1` and let `q=r/(r-1)`.  If

`E_{p_sigma}||e||^{2r} <= eta_r^{2r}`,

then Holder's inequality gives the sharp operator bound

`E_{tilde p}||e||^2 <= eta_r^2 K_r`,

where

`K_r=(E_{p_sigma} L^q)^{1/q}
    =[M_sigma(q theta)/M_sigma(theta)^q]^{1/q}
    =exp(D_q(tilde p||p_sigma)/r)`.

Sharpness here means the norm of the functional `f -> E[Lf]` from `L^r` to
`R`; scalar fields approaching `L^{q-1}` attain the dual norm after
truncation.

For the bounded-support clean law,

`M_sigma(c theta)
 = Z_{cv} exp(c^2 sigma^2||v||^2/(2t^2))`.

Hence the exact factor is

`K_r
 = exp((q-1)sigma^2||v||^2/(2t^2))
   (Z_{qv}/Z_v^q)^{1/q}`,

and the support-only bound is

`K_r <= exp(2C||v||
            +sigma^2||v||^2/(2(r-1)t^2))`.

The expectation defining the score moment is exactly under `p_sigma`; the
output error is exactly under the translated target marginal `tilde p`, or,
equivalently, under `q_{v,sigma}` after the Algorithm-1 translation.

### Endpoint behavior

- As `sigma downarrow 0`, the exact factor tends to
  `(Z_{qv}/Z_v^q)^{1/q}<=exp(2C||v||)`.
- As `sigma uparrow 1`, the Gaussian factor diverges like
  `exp(||v||^2/[2(r-1)t^2])` for `v!=0`.
- This noise/reward term is necessary: for `p=delta_0`, the `Z` ratio is one,
  so the displayed Gaussian factor is exact.
- For `v=0`, `K_r=1` at every noise level.

## Model L-infinity (`EXACT PROOF`)

Under the source-correct transform, translation is a bijection of `R^d`, so

`sup_x ||hat s_correct(x)-s_sigma^{q_v}(x)||
 = sup_y ||e(y)||`.

The same pointwise upper bound is preserved exactly.

For the frozen transform,

`sup_x||e(x+a v)-a v|| <= ||e||_infinity+a||v||`,

and the additive term is unavoidable (choose a constant error opposite to
`v`).  Thus the frozen transform does not preserve the same pointwise error
bound unless `a v=0`.

## Disposition

The `L2` no-go is a standard likelihood-ratio operator fact; the `L^{2r}`
upper bound is the direct Holder/Renyi bound.  Their correctness does not meet
the nonstandard or sampler-level positive gates.

