# Normal-stability classification

## 1. Unique-solve neighborhood

At the frozen point the pair-design minimum singular values are

- `sigma_min(Q odot R)=1`;
- `sigma_min(P odot R)=1/sqrt(b)`;
- `sigma_min(P odot Q)=1/sqrt(b)`.

The factor Frobenius norms are

- `||Q||_F=||R||_F=sqrt(k)`;
- `||P||_F=sqrt(k/b)`.

For each *input* factor perturbation bounded by

`rho_0=1/[16 sqrt(bk)]`

in Frobenius norm, the pair-design perturbation identity

`d(U odot V)=dU odot V+U odot dV+dU odot dV`

and the Frobenius product bound give, conservatively,

- `||Delta(Q odot R)||_2 < 1/2`;
- `||Delta(P odot R)||_2 < 1/(2sqrt(b))`;
- `||Delta(P odot Q)||_2 < 1/(2sqrt(b))`.

Weyl's inequality therefore keeps the three *input* designs full column rank,
with minimum singular values at least
`1/2,1/(2sqrt(b)),1/(2sqrt(b))`. Equivalently, their input-Gram minimum
eigenvalues are at least `1/4,1/(4b),1/(4b)` throughout this explicit product
ball.

The distinction between input and sequential Grams matters. Define

`K_P(P,Q,R)=Q odot R`,

`P^+(Q,R)=T_(1)K_P(K_P^T K_P)^(-1)`,

`K_Q(P,Q,R)=P^+(Q,R) odot R`,

`Q^+(Q,R)=T_(2)K_Q(K_Q^T K_Q)^(-1)`, and

`K_R(P,Q,R)=P^+(Q,R) odot Q^+(Q,R)`.

The explicit sequential domain used in the proof is the connected component
containing the Walsh point of

`U_seq={sigma_min(K_P)>1/2, sigma_min(K_Q)>1/(2sqrt(b)),`

`       sigma_min(K_R)>1/(2sqrt(b))}`.

This is an open neighborhood of the construction: all three strict
inequalities hold at the base point, and the intervening unique-solve maps are
continuous wherever already defined. On `U_seq`, the actual three sequential
Gram minima are at least `1/4,1/(4b),1/(4b)`. Every block update is a rational
function of factor entries and inverse Grams, so the full sweep is real
analytic, in particular `C^infinity`, on `U_seq`.

The radius `rho_0` is therefore a certified input-conditioning radius, not a
certified full-sweep invariant radius. Continuity implies that some Euclidean
ball around the construction lies in `U_seq`, but K1 does not compute its
largest or a useful dimension-uniform radius. This is carried as a basin
limitation rather than silently identifying input and intermediate Grams.

## 2. Linear normal verdict

The fixed set `M` is a smooth manifold of dimension `2 ell b^3`. The Jacobian
is an idempotent projection onto `T_*M`. Therefore

- every tangent multiplier is exactly `1` and comes from a local fixed curve;
- every transverse multiplier is exactly `0`;
- there is no transverse expansion;
- there is no non-gauge center or Jordan direction.

The frozen point is hence **normally attracting at the linearized fixed-
manifold level**. This statement includes all parameter directions, not only
support-preserving or Walsh-diagonal directions.

By continuity of the derivative and the local graph description of `M`, a
sufficiently small segment of `M` retains a spectral gap between tangent
multiplier `1` and normal multipliers strictly inside the unit disk. This is
the local normally attracting fixed-manifold classification required by
terminal 7.

## 3. Objective geometry

At the frozen point,

`H=(DF_*)^*DF_*`.

The coordinate decomposition shows its smallest positive eigenvalue is
`1/b`: off-block `Q` or `R` perturbations have pair-design squared gain `1/b`,
while the remaining positive blocks have gain at least this large. Thus the
objective has a genuine quadratic barrier in every Euclidean direction
transverse to `T_*M`, despite the positive residual and flat fixed directions.

This does not make the point globally optimal. Exact rank-`r` representations
of `T_r` exist because `k>=r`; the statement is local and dynamical.

## 4. Why this is not a certified basin

The explicit `U_seq` inequalities certify the local domain of the rational
sweep, and `rho_0` certifies input conditioning only. Neither proves that a
Euclidean or tubular neighborhood is mapped forward into itself. The current
audit also does not supply:

- a numerical explicit radius for a tubular neighborhood of all nearby points
  of `M`;
- a uniform nonlinear quotient contraction constant on that tube;
- a bound controlling tangential drift while normal error contracts;
- a forward-invariant sublevel/tube argument;
- a random-initialization mass bound.

Accordingly no nonlinear basin terminal is claimed. The result stops at
certified normal attraction of the local fixed manifold.
