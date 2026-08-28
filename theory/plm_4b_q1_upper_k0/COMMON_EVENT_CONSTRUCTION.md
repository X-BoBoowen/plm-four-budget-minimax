# Simultaneous Common-Event Construction

Fix `z in [1,cn]`.  Use the finite allocation `z'=z+log(64)` in every
primitive inequality; the additive constant is absorbed in `delta_z`.

## Sub-events

1. `E2-fit(z)`: all D2 treatment and joint-fit multiplier/quadratic shells.
2. `E2-R(z)`: uniformly over `f in H`, the D2 processes `xi f` and `m0 f`.
3. `E1-X(z)`: uniformly over `f in H`, the D1 covariate processes `m0 f`
   and `f^2`, plus the fixed conditional norm of `tilde m-m0`.
4. `E1-den(z)`: conditional on `F2`, the denominator multiplier/quadratic
   terms for the fixed fitted `e_pi`.
5. `E1-u(z)`: conditional on `FX`, the weighted treatment residual process
   with coefficient `r_m`.
6. `E1-eps(z)`: conditional on `FT`, the weighted outcome residual processes.

Within each sub-event, dyadic shells receive `z'+2j`; their geometric failure
sum is at most `C exp(-z')`.  The six family failures sum to at most
`K exp(-z)`.

## Deconditioning order

First establish `E2-fit intersect E2-R` on D2.  Conditional on each realized
D2, `E1-X` and `E1-den` have failure at most `C exp(-z)` with constants not
depending on that realization.  Conditional on `(D2,X_1:n)`, `E1-u` has the
same bound because the `u_i` remain centered and independent.  Conditional
on `(D2,X_1:n,T_1:n)`, `E1-eps` has the same bound.  Iterated expectation and
the union bound give

`P(E_z^c)<=K exp(-z)`

for their intersection `E_z`.  Neither independent sample moment is replaced
by the other; they merely coexist on the intersection.

The event is defined separately for each `z`.  No simultaneous-in-`z` claim
is used.  Random fitted indices enter only after the relevant uniform
sub-event has been constructed.

