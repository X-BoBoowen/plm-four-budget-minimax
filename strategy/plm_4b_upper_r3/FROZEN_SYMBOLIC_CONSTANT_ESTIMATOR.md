# Frozen Symbolic-Constant TAME-Only Estimator

Freeze time: `2026-08-14T17:15:11.6196674+08:00`.

Status: `FROZEN / CANDIDATE / UNPROVED`.

## Fixed regularity inputs

Let `B0>=3` be the single fixed envelope dominating all source bounds on
`Y,T,beta,mu,pi,u,epsilon`; let `v_->0` and `v_+<infinity` bound the constant
conditional variance of `u=T-pi0(X)`; and let `c_rad>=1` be the fixed
all-radii complexity constant. They are model-wide constants, not inputs
depending on `n,a,s,b,t,P` or a class instance.

Every capital constant below is the deterministic value defined in
`CONSTANT_DEPENDENCY_DAG.md`. No proof-local enlargement is allowed.

## Public inputs and split

The estimator receives `2n` observations split into `D1,D2`, public
representations of `G_mu,G_pi`, budgets `(a,s,b,t)`, `n`, and the fixed
regularity tuple `(B0,v_-,v_+,c_rad)`. It receives no true nuisance, unknown
distribution, near-best approximant, realized error, or candidate risk.

Put

\[
x=a+s,\quad y=b+t,\quad h_n=\sqrt{\log(en)/n},
\]

\[
\bar s=C_{rad}(s\vee h_n),\qquad
\bar t=C_{rad}(t\vee h_n),\qquad \rho_n=n^{-6},\quad\tau_n=n^{-12}.
\]

Let `B_pi=2B0` and `B_all=6B0`. Define

\[
d_\pi=\min\{B_\pi,K_d(y+\bar s+\rho_n)\},
\]

\[
d_{all}=\min\{B_{all},K_d(x+y+\bar t+\rho_n)\},
\]

and

\[
\lambda_O=K_\lambda(\bar s/d_\pi)^2,\qquad
\lambda_R=K_\lambda(\bar t/d_{all})^2.
\]

All radii and tuning parameters are strictly positive.

## Frozen measurable interface M1

Each public class is supplied with a fixed countable pointwise-dense
subclass, measurable evaluation maps, and a public enumeration. Initial ERMs
select the first enumerated element whose objective is within `tau_n` of the
enumerated infimum. Finite-dimensional O/R programs use the measurable
enumerations described in `MEASURABILITY_OPTIONS.md`. This defines an
ordinary sample-measurable estimator. Whether M1 is equivalent to the
literal arbitrary set-valued Appendix quantifier is a terminal gate, not an
assumption that may be erased.

## Initial fits

On `D2`, take the M1 `tau_n`-approximate minimizers of the same joint outcome
and treatment square-loss objectives used in R2. No function clipping or
projection outside the public classes is permitted.

## Branches

- If `x<=y` and `bar_s<=eta`, run O.
- If `y<x` and `bar_t<=eta`, run R.
- Otherwise output zero.

A/D procedures and scores do not exist.

## O program

Use the R2 O objective exactly, with `lambda_O` above and the floor
`v_-/2` in the initialization denominator. The M1 oracle returns a
`tau_n`-approximate minimizer. If the normalization hyperplane is empty, or
the infimum is not finite, return zero. The O output is
`P_{n,1}(Y-hat_mu)hat_a`.

## R program

Use the R2 two-sample R objective exactly, with `lambda_R` above. The final
denominator is

\[
\widetilde D_R=(v_-/2)\vee P_{n,1}(T-\widehat\pi)^2.
\]

The M1 oracle returns a `tau_n`-approximate minimizer. The R output is the
corresponding normalized residual product.

## Final clipping and boundaries

Clip the selected scalar to `[-3,3]`. Ties `x=y` go to O. Safe-boundary
equalities `bar_s=eta` and `bar_t=eta` are eligible. `n=1` and all zero-budget
cells are handled by the same public rule; no post-data branch is added.

