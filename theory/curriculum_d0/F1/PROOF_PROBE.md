# F1 proof probe

## Exact update and decomposition

For sample `i=(x_i,y_i)`, gate vector `g_i(theta)`, residual
`r_i=f_theta(x_i)-y_i`, and every neuron `j`, the selected convention gives

```
a_j+ = a_j - eta r_i g_ij z_ij
w_j+ = w_j - eta r_i a_j g_ij x_i
b_j+ = b_j - eta r_i a_j g_ij.
```

On a frozen gate assignment `G`, write this polynomial map as `P_i^G`; the
native guarded map is `U_i`.  For two samples the following is an exact
add-and-subtract identity, with no small-step expansion:

```
U_j U_i - U_i U_j
= (P_j^G P_i^G - P_i^G P_j^G)
  + [(U_j U_i-P_j^G P_i^G) - (U_i U_j-P_i^G P_j^G)].
```

The first term is the fixed-cell map commutator and the bracketed term is the
gate-event residual.  Within a common fixed cell the residual is exactly zero;
the fixed-cell maps are degree-three polynomial maps, so their two-step
composition is finite polynomial algebra, not merely BCH asymptotics.

## Matched witness — EXACT PROOF

Use `d=m=1`, `theta_0=(a,w,b)=(1,1,-1/2)`, learning rate `eta=1`, and
samples `A=(x=1,y=2)`, `B=(x=0,y=0)`.  Initial gates are `g_A=1,g_B=0`.
Freezing those gates makes the `B` map the identity, hence the fixed-cell swap
summary is exactly `(0,0,0)`.

The native curricula give

```
AB: theta=(0,5/2,-33/16), empirical risk=1,
BA: theta=(7/4,5/2,1), empirical risk=1285/256.
```

Their exact parameter swap is `(-7/4,0,-49/16)`, entirely equal to the
gate-event residual, and every decomposition residual is zero.  The risk gap
is `1029/256`.  Thus the frozen-cell surrogate with the same initial loss,
Hessian, data multiset, and zero commutator summary cannot recover the native
outcome.

The sharp first-crossing boundary follows directly after sample `A`:
`z_B^+=-1/2+3 eta/2`; `B` stays dead for `eta<1/3`, lies on the derivative-zero
boundary at `eta=1/3`, and is active for `eta>1/3`.

## First unavoidable obligation

Turning the identity into a characterization requires compressing the full
guarded itinerary into an observable quantity that predicts terminal function
without replaying the branch maps.  The witness proves the need for gate-event
information but does not supply such a compression.

