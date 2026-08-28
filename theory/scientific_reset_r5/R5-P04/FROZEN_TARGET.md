# R5-P04 Frozen Target

**Freeze time:** `2026-08-11T19:28:03.6178418+08:00`  
**Status:** `FROZEN BEFORE PROBE OBSERVATION`

## Immutable B1 theorem

For every square-integrable soft gate vector `g` and declared balance-scope
sigma-field `S`,

`E ||E[g|S]||_2^2 - ||E g||_2^2
 = E ||E[g|S]-E g||_2^2 >= 0`.

Thus moving from global balance to scope-conditioned balance adds exactly the
between-scope routing variance for the quadratic proxy.

## Immutable B2 kernel

Let `z` be uniform on `{-1,+1}`,
`g(z)=((1+t z)/2,(1-t z)/2)` with `t∈[-1,1]`, experts output `(+a,-a)`, target
`y=z`, ridge `μa^2` with `μ>0`, and scope penalty weight `λ≥0`. Per-domain
scope minus global scope is `t^2/2`. After minimizing over `a`, the objective is

`F_λ(t)= μ/(t^2+μ) + (λ/2)t^2`.

Its complete global-minimizer characterization is frozen as:

- `t^2=0` iff `λ >= 2/μ`;
- `t^2=1` iff `0 <= λ <= 2μ/(1+μ)^2`;
- `t^2=sqrt(2μ/λ)-μ` in the strict intermediate regime.

At equality boundaries adjacent descriptions agree. For global-only balancing,
the scope-difference penalty is zero and every minimizer has `t^2=1`.

## Theorem-drift prohibition

The kernel cannot be repaired by hard top-k routing, proper-routing labels,
frozen experts, a different regularizer, unequal domains, or finite-sample
noise. Failure kills R5-P04. Success does not prove the finite-domain spectral
lift.

## Resource cap

Exact fractions with numerators/denominators at most 32; at most 4,096
parameter cases; one process under 120 seconds; no optimizer, Monte Carlo, GPU,
or hidden oracle.

