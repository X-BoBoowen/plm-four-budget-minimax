# R Denominator Certificate

Condition on `F2=sigma(D2)`.  Then `e_pi` is fixed before D1.  With
`v=E(u^2|X)` constant,

`D=P1(u-e_pi)^2=v+||e_pi||_2^2+Delta_D`,

`Delta_D=(P1-P)u^2-2P1(u e_pi)+(P1-P)e_pi^2`.                         (D1)

For every `1<=z<=cn`, conditional Bernstein gives on an event of conditional
failure `K exp(-z)`

`|(P1-P)u^2|<=K(w_z+w_z^2)`,

`|P1(u e_pi)|<=K{||e_pi||_2 w_z+w_z^2}`,

`|(P1-P)e_pi^2|<=K{||e_pi||_2 w_z+w_z^2}`.                           (D2)

The last two bounds are legal fitted-index bounds because `e_pi` was frozen
using independent D2 before D1 was exposed.  To expose every approximation
cross term, for deterministic `g_pi` write `e_pi=h_pi+r_pi`; then

`P1u e_pi=P1u h_pi+P1u r_pi`,

`(P1-P)e_pi^2=(P1-P)h_pi^2
 +2(P1-P)(h_pi r_pi)+(P1-P)r_pi^2`.

The represented square, fixed-multiplier cross term and fixed square are
respectively K0 quadratic, multiplier and single-function Bernstein rows.
Equivalently, the conditional fixed-function version in (D2) bounds their
sum; no random D1 index is inserted.

Since all fitted functions are bounded, (D1)--(D2) imply

`|Delta_D|<=K(w_z+w_z^2)`.                                           (D3)

Choose the frozen regularity-dependent endpoint `c>0` so that the right side
of (D3) is at most `v_-/2` for `z<=cn`.  The same event has

`D>=v+||e_pi||_2^2-v_-/2>=v_-/2`,

and the deterministic envelopes give `D<=K_den`.  Its fixed denominator
failure is also `<=K exp(-c_0 n)` and hence `<=K exp(-z)` throughout the
registered range after reducing `c` and fixing `K`.

For the influence perturbation, (D1), (IF1), and a level-`z` bound
`|I|<=K w_z` yield

`|(D^{-1}-v^{-1})I|
 <=K{(y+r)^2w_z+w_z^2+w_z^3}`.                                     (D4)

Thus the perturbation produces no unregistered form: its pieces are assigned
to Z01 with bounded budget coefficient, Z04, and Z06.

On this event truncation is inactive.  On its complement the estimator is
still defined by the `v_-/2` floor and final clipping.  For `n=1` (or any
finite `n` for which the registered interval is empty), the deterministic
clipped loss `<=6` is bounded by `6q`; the probability statement remains
valid after enlarging the fixed `K`.  Population positivity alone is never
used as an empirical lower bound.
