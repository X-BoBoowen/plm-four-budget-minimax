# Registered one-dimensional smooth-gradient falsifier

## Construction (`EXACT PROOF`)

Take `d=1`, `p=delta_0`, any `sigma in (0,1)`, and `v>0`.  This satisfies the
bounded-support assumption (for any source-legal `C_norm>=1`).  The clean tilt
is still `delta_0`; hence

`p_sigma=q_{v,sigma}=N(0,sigma^2)` and
`s_sigma^p(x)=s_sigma^{q_v}(x)=-x/sigma^2`.

Set `theta=v/t` and `a=sigma^2/t`.  For `Y=X+a v`,

`Y~N(a v,sigma^2)` and
`L(y)=d Law(Y)/d N(0,sigma^2)
     =exp(theta y-sigma^2 theta^2/2)`.

Let

`psi(u)=exp(-1/[u(1-u)])` for `0<u<1`, and `psi(u)=0` otherwise.

Then `psi` is nonzero and `C_c^infinity`.  With `gamma_sigma` the
`N(0,sigma^2)` density, define

`A_R=int psi(y-R)^2 gamma_sigma(y)dy > 0`,
`e_R(y)=A_R^{-1/2} psi(y-R)`.

This is an explicit smooth scalar field with

`E_{p_sigma} e_R^2=1`.

It is also a gradient field: define

`phi_R(y)=int_{-infinity}^y e_R(u)du`;

then `phi_R in C^infinity(R)` and `phi_R'=e_R`.  Adding it to the Gaussian
score even produces the gradient of a normalizable smooth density, although
that stronger fact is not needed.

## Diverging amplification (`EXACT PROOF`)

Because the support of `e_R` is `[R,R+1]` and `L` is increasing,

`E_{tilde p} e_R^2
 = int e_R(y)^2 L(y) p_sigma(dy)
 >= exp(theta R-sigma^2 theta^2/2)`.

Thus

`E_{tilde p}e_R^2/E_{p_sigma}e_R^2 -> infinity` as `R->infinity`.

For a sequence whose base error vanishes, put

`g_R=exp(-theta R/4)e_R`.

Then

`E_{p_sigma}g_R^2=exp(-theta R/2)->0`, while

`E_{tilde p}g_R^2
 >=exp(theta R/2-sigma^2 theta^2/2)->infinity`.

All normalizers and integrals are exact; no grid or floating-point search is
used.

## Frozen-target falsification (`EXACT PROOF`)

The tail family strengthens the operator audit for the source-correct map.
For the frozen map, an even smaller certificate suffices: set `e=0`.  The base
error is zero, but the transformed oracle differs from the true target score
by `-a v`, with squared target-marginal error `a^2v^2>0`.

## What this does and does not prove

- Proved: base-`L2` to translated-target-`L2` operator norm is unbounded, even
  for smooth gradient errors and an explicit bounded-support base law.
- Proved: the frozen transformed oracle can fail an approximate-target-score
  premise even with an exact base oracle.
- Not proved: any particular reverse sampler's output stays a constant
  distance from `q_v`.  Non-applicability of a robust theorem is not a sampler
  lower bound.

