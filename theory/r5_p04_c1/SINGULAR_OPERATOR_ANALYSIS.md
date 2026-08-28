# Singular Scope-Operator Analysis

Status: independent quotient/attainment audit.  
Notation: `V=V_S`, `P_R=V V^dagger`, `P_N=I-P_R`, and `p=E-1`.

## 1. Range/null decomposition

For every prediction matrix `W`, write

`W_R=W P_R`, `W_N=W P_N`.

The transformed observable factor is

`X=W V^{1/2}=W_R V^{1/2}`;

`W_N` is erased. Gate components in `ker(V)` are therefore unpenalized by the
scope objective. They are not necessarily task-inactive: task activity is
measured by `C P_N` (equivalently by `P_N M P_N`).

## 2. Unrestricted factor infimum

For every factorization of `W`, the positive-range argument gives the lower
bound

`(mu/2)||A||_F^2+lambda||V^{1/2}K||_F^2
 >=tau||W V^{1/2}||_*`, `tau=sqrt(2mu lambda)`.

Assume `lambda>0` and `rank(W)<=p`. Factor the range part optimally. Components
of `W_N` already in `col(W_R)` can be encoded by adding null-space rows to
the same `K` without changing `A` or `V^{1/2}K`. Any remaining output-column
directions can be represented by extra contrast factors, with their `A`
columns scaled by `epsilon` and their null-space `K` columns by
`epsilon^{-1}`. Because their `V` penalty is zero, their extra cost tends to
zero. The required number of factor columns is exactly bounded by
`rank(W)<=p`.

Thus the unrestricted fixed-`W` infimum is

`R_V(W)=tau||W V^{1/2}||_*`

on `rank(W)<=p` and `+infinity` outside the factor rank budget. On the
unrestricted-rank convex domain it is a **seminorm**, not a norm: every
`W=W P_N` has value zero.

## 3. Attainment

The singular infimum is attained precisely when a minimum factorization of
`W_R V^{1/2}` has an `A`-column space capable of representing `W_N`. In
particular:

- if `W_N=0`, attainment holds;
- if `col(W_N) subseteq col(W_R)`, attainment holds after a null-space
  adjustment of `K`;
- if `W_N` has an output component outside `col(W_R)`, the lower bound is
  approached by the reciprocal scaling above but is not attained;
- for a pure nonzero null prediction `W_R=0`, the infimum is zero and is not
  attained.

This nonattainment is erased if one writes only the convex seminorm. It is a
factor-level fact, not a new threshold.

## 4. Quotient and polar

On the quotient by matrices `W P_N`, identify `W` with `W_R`. The quotient
norm is `||W_R V^{1/2}||_*`. Its Frobenius polar, lifted back to the original
space, is finite only for dual matrices `Z` satisfying `Z P_N=0`, and then

`R_V^circ(Z)/tau=||Z V^{dagger/2}||_op`.

Indeed `W_R=(W V^{1/2})V^{dagger/2}` and

`<Z,W_R>=<Z V^{dagger/2}, W V^{1/2}>`.

If `Z P_N!=0`, the polar is infinite because the seminorm gives zero cost to
arbitrary multiples of a null prediction paired nontrivially with `Z`.

## 5. Infinite threshold

At `W=0`, the task gradient is `-2C`. A finite zero-subgradient condition is
possible only if

`C P_N=0`, equivalently `ker(V) subseteq ker(C)`, equivalently
`ker(V) subseteq ker(M)`.

If this fails, a task-active `v in ker(V)` has no scope penalty and supplies
a rank-one contrast descent for every finite `lambda`; the convex polar and
the frozen extended quotient both give `lambda_c=+infinity`.

If the range condition holds, the finite polar condition is

`2||C V^{dagger/2}||_op <= sqrt(2mu lambda)`,

whose square is exactly

`lambda >= (2/mu)
 lambda_max(V^{dagger/2} C^T C V^{dagger/2})`.

This is the frozen finite generalized quotient.

## 6. Simplex warning

The reciprocal scaling used for `W_N` sends the null part of `K` to infinity.
The finite-support simplex polytope is bounded in the frozen, full-rank
feature coordinates, so that sequence is generally illegal. Therefore the
singular global factor infimum above is an unconstrained relaxation, not the
exact induced penalty of the simplex-feasible model. The zero-onset result
survives because its descent uses arbitrarily small `K`, not unbounded `K`.

