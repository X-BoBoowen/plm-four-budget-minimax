# XOP-001-K0 Frozen Source Model

**Freeze time:** `2026-08-10T15:30:59.2693548+08:00`

## Primary source

David Klindt, Yann LeCun, Randall Balestriero, *When Does LeJEPA Learn a
World Model?*, arXiv:2605.26379v1 (2026),
`https://arxiv.org/html/2605.26379`.

The source proves the matched-dimension result and explicitly asks what happens
when encoder output dimension is wrong. K0 studies only the literal measurable
dimension-mismatch extension specified by the PI.

## Probability model

For `n>=1` and `0<rho<1`, let

`Z ~ gamma_n=N(0,I_n)`, `eta ~ gamma_n`, `eta independent of Z`, and

`Z'=rho Z+sqrt(1-rho^2) eta`.

Then `(Z,Z')` is jointly Gaussian, both marginals are `gamma_n`, and their
cross-covariance is `rho I_n`.

## Learner and feasible class

For output dimension `m>=1`, the learner is a measurable map
`h=(h_1,...,h_m):R^n->R^m`. Its exact feasible class is

`H_{n,m}={h measurable : h_# gamma_n=gamma_m}`.

Equivalently, `h(Z)` is an `m`-dimensional standard Gaussian vector. Thus each
coordinate has mean zero and variance one, and distinct output coordinates are
independent and orthogonal in `L^2(gamma_n)`. No continuity or realization by a
finite neural network is part of the class.

## Objective

`L_{n,m,rho}(h)=E ||h(Z')-h(Z)||_2^2`.

Let the OU noise operator be

`(T_rho f)(z)=E[f(rho z+sqrt(1-rho^2)eta)]`.

Define

`C_{n,m,rho}(h)=sum_{i=1}^m <h_i,T_rho h_i>_{L^2(gamma_n)}`.

Stationarity and the Gaussian output constraint give the exact identity

`L_{n,m,rho}(h)=2m-2C_{n,m,rho}(h)`.

## Frozen question

- Undercomplete: characterize the infimum and all equality cases for `m<=n`.
- Overcomplete regular obstruction: decide locally Lipschitz feasibility for
  `m>n` without conflating it with continuity.
- Overcomplete measurable pathology: establish measurable feasibility and its
  lack of ordinary geometry.
- Overcomplete original objective: determine whether the measurable class has
  a sharp, nonroutine optimizer/supremum structure with ML significance.

Nothing else is in scope.
