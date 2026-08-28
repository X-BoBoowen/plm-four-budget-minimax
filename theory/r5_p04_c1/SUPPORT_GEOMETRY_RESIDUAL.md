# Frozen Support-Geometry Residual Audit

Status: bounded H1 audit only; no new theorem is authorized or claimed.

## Pre-registered question

Under identical task covariance, scope operator, and collapse threshold, what
exact geometry of the simplex-feasible gate polytope controls post-threshold
interior versus boundary specialization?

## Allowed quantities and exact definitions

For `v in R^r`, `w in 1_E^perp`, and uniform gate coordinate `u_e=1/E`, define
the positive radial extent

`R(v,w)=min_{j,e: w_e phi(x_j)^T v<0}
 u_e/[-w_e phi(x_j)^T v]`.

This is quantity 1 and is an evaluation of quantity 2, the radial/support
function of `Kcal`. Quantity 3 is the collection of facet normals
`phi(x_j)e_e^T` projected onto the task-active generalized eigenspace. Quantity
4 is the Minkowski gauge of `Kcal` (or the atom set of legal rank-one
contrasts). Quantity 5 is the factor width `E-1` and the resulting prediction
rank budget.

All are observable from the declared finite population/features and expert
count; none is defined through the final error.

## Exact candidate statement at the only already-justified level

Conditioned on a one-dimensional rank-one branch `K=t v w^T` being globally
dominant, its legal path is `0<=t<=R(v,w)`. If the unconstrained scalar profiled
minimum has amplitude `t_free`, the constrained minimum is interior exactly
when `0<t_free<R(v,w)` and lies on the facet exactly when
`t_free>=R(v,w)` with negative derivative at the endpoint. T5 is an exact
instance of this conditional statement.

This is not a new characterization: the global-dominance premise contains the
missing multi-direction problem.

## Dependency graph for a genuine multi-expert characterization

`(Sigma,V,M)` and gate facets
-> identify every task-active candidate subspace
-> **Bridge A:** prove which ranks/directions can contain a global minimizer
-> **Bridge B:** control cross-direction and cross-expert coupling in
`K^T Sigma K` under the polytope
-> compare the induced nonhomogeneous gauge across facets
-> necessary/sufficient interior-versus-boundary rule
-> ML scope/expert-count consequence.

Both Bridges A and B are nonstandard and logically independent. Atomic-norm
language does not supply them, and T5 supplies neither. The residual therefore
fails the frozen “one additional central bridge” gate.

## Collision risk

- The radial/support function and Minkowski gauge are standard convex objects.
- Projective tensor/atomic norm theory already turns structured factor atoms
  into gauges.
- NMF and constrained matrix factorization already establish that factor
  facets and rank limits change paths/global optima.
- A paper would need a MoE-specific necessity/sufficiency theorem, not a new
  name for `R(v,w)`.

Collision risk is **high at the object level** and unresolved at the more
ambitious coupling-theorem level.

## Bounded falsifier design (not executed)

Within rational finite domains with `r=2`, `E=3`, and support at most five,
construct pairs matching `Sigma,V,M`, the five allowed geometric summaries,
and factor rank, then exactly profile `A` and compare all polytope cells. A
certified pair with different interior/boundary optima would falsify
sufficiency of the allowed summaries. Exhaustion or a search non-hit would be
`NON-HIT — ZERO EVIDENCE`; only a full finite-cell certificate could count.

No such search was run in C1, because the current one-bridge and collision
gates already fail.

## Verdict

`NOT PAPER-ELIGIBLE`.

T5 identifies a computable radial quantity only on a preselected scalar
branch. It does not expose a single field-distinct controller for general
finite-domain, multi-expert specialization, and lifting it requires at least
two independent nonstandard bridges. H1 therefore fails; Park is not legal.

