# R5-P04 Probe Result

**Disposition:** `POSITIVE EXACT KERNEL; PROVISIONAL-IDEA GATES PASSED`  
**Evidence class:** `EXACT` for B1 and the complete scalar B2 phase diagram.

## B1 analytic certificate

Let `m_S=E[g|S]` and `m=Eg`. The tower property gives `E m_S=m`. Therefore

`E||m_S-m||²
 = E||m_S||² - 2<E m_S,m> + ||m||²
 = E||m_S||² - ||m||²`.

This is nonnegative and identifies exactly what narrower-scope quadratic
balancing adds relative to global balancing: between-scope routing variance.
For the frozen gate,

`g(z)-(1/2,1/2)=(tz/2,-tz/2)`,

so its squared norm is `t²/2` for either domain. Exact validation at
`t=0,1/2,2/3,1` returned `0,1/8,2/9,1/2`.

## B2 analytic certificate

The task-plus-ridge term is `(1-at)²+μa²`. Its unique minimizer is
`a_*(t)=t/(t²+μ)`, and substitution gives `μ/(t²+μ)`. Put `x=t²∈[0,1]`:

`f(x)=μ/(x+μ)+(λ/2)x`,

`f'(x)=-μ/(x+μ)²+λ/2`, and
`f''(x)=2μ/(x+μ)³>0`.

Hence `f` is strictly convex. If `f'(0)≥0`, equivalently `λ≥2/μ`, its
minimizer is `x=0`. If `f'(1)≤0`, equivalently
`λ≤2μ/(1+μ)²`, its minimizer is `x=1`. Otherwise the unique stationary point
lies in `(0,1)` and solves

`x=sqrt(2μ/λ)-μ`.

At both equality boundaries the adjacent formula returns the same endpoint.
For global-only balance, the variance penalty vanishes and the reduced task
term is strictly decreasing in `x`, so `x=1`.

The rational validator checked nine parameter cases, all three regimes and
both threshold equalities. The interior case `(μ,λ)=(1,8/9)` gave the exact
minimizer `x=1/2` and objective `8/9`, below both endpoints. No exact
counterexample was found; again, the analytic proof rather than the non-hit is
the certificate.

## Scientific meaning

The batch/scope choice is not merely an estimator-noise detail in this model.
It changes the population objective by a conditional routing-variance
operator and induces two sharp critical values separating symmetric,
partially specialized, and fully specialized solutions. This supplies a real
mechanism behind the source-verified observation that micro-batch balancing
can suppress domain specialization while global-batch balancing preserves it.

## Remaining formalization obligations

1. Lift B1/B2 to finitely many domains and experts and identify the precise
   generalized-eigenvalue threshold under a declared soft-gate tangent model.
2. Prove that higher-order terms preserve the predicted local-to-global phase
   transition, or state the sharp conditions under which they do not.
3. Map the quadratic population proxy to the native differentiable LBL
   statistic without hard-routing, proper-routing, or large-model assumptions.

These are the two declared bridges and their standard lift, not completed
proofs. No top-k, training dynamics, or finite-sample claim is authorized.

