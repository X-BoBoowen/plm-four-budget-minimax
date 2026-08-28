# Independent Convex-Dual/KKT Proof of T3

This proof uses the factor variational identity and convex subgradients, not
the frozen F0 matrix-resolvent inequality.

## Claim audited

For every frozen finite population, `E>=2`, `mu>0`, and `lambda>=0`, the
symmetric prediction is globally optimal in the objective-relevant quotient
if and only if `lambda>=(2/mu)rho(M,V)`. Below a finite threshold it has an
arbitrarily small feasible descent; a task-active kernel direction gives an
infinite threshold; and the finite positive onset-curvature multiplicity is
`q(E-1)`.

## Step 1 — global lower envelope

For every legal `(A,K)` and `W=AK^T`, trace/operator duality and weighted
AM--GM give

`(mu/2)||A||_F^2+lambda||V^{1/2}K||_F^2
 >=tau||W V^{1/2}||_*`,

with `tau=sqrt(2mu lambda)`. Therefore the legal objective is bounded below
by the weighted trace-norm convex objective `F(W)` in
`ZERO_THRESHOLD_EQUIVALENCE.md`.

If `lambda>=lambda_c`, its zero-subgradient condition holds. Hence
`F(W)>=F(0)=E||Y||^2` for every `W`, and every legal factor pair has objective
at least the symmetric value. This proves global sufficiency without any
claim that all convex `W` are simplex/rank representable.

## Step 2 — finite below-threshold descent

Suppose finite `lambda<lambda_c`. There is `v` with `v^T Vv>0` and

`lambda v^T Vv-(2/mu)v^T Mv<0`.

Choose unit `w in 1_E^perp`. The factor Hessian restricted to
`K=t v w^T`, `A=t a(Cv)w^T` is minimized in the expert coefficient at the
linearized ridge optimum and has reduced coefficient

`lambda v^T Vv-(2/mu)v^T Mv`.

The prediction/task and regularizer expansions contain only finite
polynomials/rational inverses near zero, so the strictly negative quadratic
coefficient gives a decrease for all sufficiently small nonzero `t`.
Because the uniform gate is interior on finite support, such `K` is legal.
The witness has rank one and works for every `E>=2`. Thus zero is not local
and therefore not global.

## Step 3 — task-active blind direction

If some `v in ker(V)` has `Cv!=0`, the same rank-one restriction has zero
balance coefficient and strictly negative profiled task coefficient. It gives
small legal descent for every finite `lambda`. This proves the infinite
threshold branch without inverting `V`.

If `ker(V) subseteq ker(C)`, quotient the blind directions and apply Steps 1
and 2 on `range(V)` using `V^{dagger/2}`.

## Step 4 — equality and strictness

At equality the convex KKT inequality is valid. Since `Sigma` is positive
definite, `Tr(W Sigma W^T)` is strictly convex in `W`; adding a convex
seminorm preserves strict convexity. Hence the convex minimizer is uniquely
`W=0`. Any legal task-active pair with nonzero prediction is strictly worse.
Pairs differing only by a zero-prediction, zero-`V` gate direction are the
objective-invisible modes already removed by the frozen quotient.

## Step 5 — multiplicity

Let the largest finite generalized eigenspace of `(M,V)` have dimension `q`.
After eliminating the expert coefficient to second order, the zero quadratic
gate directions at threshold are

`{v w^T: v in G_top, w in 1_E^perp}`.

This tensor product has dimension `q(E-1)`. The associated expert component
is fixed linearly by `C v` at the zero-curvature direction. Repeated
eigenvalues change `q` but not the product form. These are onset-curvature
modes, not a claim of distinct nonlinear branches.

## Independent-proof verdict

All ten frozen audit items pass: global iff, equality, task-active
strictness, singular `V`, finite `E`, rank one, simplex interior, contrast,
objective-invisible quotient, and `q(E-1)` multiplicity. No discrepancy with
the frozen statement was found. The proof also exposes that the global
sufficiency is the standard convex zero-KKT certificate plus a factor lower
bound.

