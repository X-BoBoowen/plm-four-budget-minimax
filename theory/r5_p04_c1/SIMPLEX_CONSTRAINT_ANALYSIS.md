# Simplex, Rank, and Expert-Count Analysis

Status: independent constraint audit of the frozen model.

## 1. Exact constrained induced object

Let `Kcal` be the frozen finite-support gate polytope and define

`R_Kcal(W)=inf{(mu/2)||A||_F^2+lambda Tr(K^T V K):
 A K^T=W, A1=K1=0, K in Kcal}`.

The value is `+infinity` when no such factors exist. In general this is not
the homogeneous weighted nuclear norm: `Kcal` is bounded, is not closed under
arbitrary scaling, and its coordinate facets are not invariant under general
orthogonal rotations of `1_E^perp`.

The unconstrained variational formula gives the universal lower bound

`R_Kcal(W)>=sqrt(2mu lambda)||W V^{1/2}||_*`

for `lambda>0`, but equality can be strict because the balanced SVD factors
may violate a gate facet. Thus induced nuclear-norm equality does **not** hold
for all `W` in the frozen model.

## 2. Neighborhood of zero

For positive-definite `V`, a rank-`<=E-1` matrix on a fixed ray has balanced
minimum factors of size `O(||W||^{1/2})`. Since `K=0` is strictly inside every
finite gate inequality, those factors are simplex-feasible for all
sufficiently small magnitudes on the ray. Hence the trace-norm representation
is locally attainable around zero for the directions required by the
threshold calculation.

This statement is deliberately not extended uniformly to singular blind
directions: the unconstrained minimum there can require `K` to diverge, so
the simplex can change the induced cost even arbitrarily close in prediction
space. The factor-space zero descent remains available because it starts with
small `K` directly.

## 3. Expert count and rank

The contrast factor width is `p=E-1`.

- Every feasible prediction satisfies `rank(W)<=E-1`.
- The zero-threshold necessity witness has rank one and therefore exists for
  every frozen `E>=2`.
- Global sufficiency uses a lower bound valid for every factorization and is
  unaffected by a tighter rank budget.
- A complete post-threshold path can depend on `E` because higher-rank
  prediction branches may be absent; that dependence is not encoded by the
  generalized eigenvalue alone.

Accordingly, the finite-expert restriction does not alter T3's zero threshold
but can alter nonzero minimizers.

## 4. Contrast and permutation

The constraints `A1=K1=0` replace the nominal factor width by `E-1` and remove
the common-column component. They do not alter the rank-one onset because a
nonzero `w in 1_E^perp` always exists. Expert permutations preserve the
simplex and objective. General contrast rotations preserve the unconstrained
factor penalty but generally rotate coordinate facets and are not legal
symmetries of `Kcal`.

## 5. Sufficiency and necessity mechanisms

**Global sufficiency.** If the unconstrained convex weighted trace-norm
problem has `W=0` as a minimizer, every legal factor pair has objective at
least that convex minimum. The simplex and rank restrictions can only remove
competitors. Thus the `lambda>=lambda_c` half of T3 is a direct consequence
of the convex relaxation once its zero-KKT condition is computed.

**Necessity.** If `lambda<lambda_c`, choose a generalized-Rayleigh direction
`v` and any unit `w in 1_E^perp`. Factors of the form
`K=epsilon k v w^T` and `A=epsilon a (C v) w^T` remain feasible for all small
`epsilon`, and the negative factor Hessian gives descent. Only the fact that
zero is interior is used. Rank one suffices.

Thus simplex feasibility does not supply a nonstandard bridge for the frozen
collapse threshold; it affects the post-threshold/nonzero path.

## 6. T5 interpretation

Along a scalar generalized-eigendirection `v` and contrast `w`, the largest
legal amplitude is the radial value

`R(v,w)=min_{j,e: w_e phi(x_j)^T v<0}
 [u_e/(-w_e phi(x_j)^T v)]`,

with `+infinity` for an empty limiting set. This is a radial/support-function
description of a finite polytope. T5 holds because two supports with the same
second-order operators can have different `R(v,w)`, causing the same reduced
one-dimensional objective to be truncated at different points.

That is a correct limitation of the spectral phase diagram. By itself it does
not characterize multi-direction, multi-expert global specialization and is
not more than the standard fact that constrained factor paths depend on the
feasible set beyond local curvature.

