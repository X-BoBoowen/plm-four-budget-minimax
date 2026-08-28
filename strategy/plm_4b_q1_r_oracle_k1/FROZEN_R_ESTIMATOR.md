# Frozen R Estimator and Information Flow

Freeze time: `2026-08-23T16:01:10.4221545+08:00`.

This file imports the R3 M1 estimator without modification.

## Public input and split

The input is a fixed public M1 pair `(G_mu,G_pi)`, public budgets
`(a,s,b,t)`, the regularity tuple `(B0,v_-,v_+,c_rad)`, `n`, and `2n` i.i.d.
tuples split into independent halves `D1,D2` of size `n`.  Put

`x=a+s`, `y=b+t`, `h_n=sqrt(log(en)/n)`,

`bar s=C_rad(s vee h_n)`, `bar t=C_rad(t vee h_n)`,
`rho_n=n^-6`, `tau_n=n^-12`,

`B_pi=2B0`, `B_all=6B0`,

`d_all=min{B_all,K_d(x+y+bar t+rho_n)}`,

`lambda_R=K_lambda(bar t/d_all)^2`.

All capital constants are the exact deterministic nodes of the frozen R3
constant DAG.  In particular, no proof-local enlargement is allowed.

## Initial fits on D2

Using the fixed M1 enumerations, choose the first candidates within `tau_n`
of the enumerated infima of

`P2(Y-beta T-g(X))^2`, over rational `beta in [-3,3]` and `g in G_mu`,

and `P2(T-g(X))^2`, over `g in G_pi`.

Call them `(hat beta0,hat mu)` and `hat pi`.  They use no D1 observation.

## D1-covariate edit

For D1 covariates set

`tilde m_i=hat beta0 hat pi(X_i)+hat mu(X_i)`.

For `f in Delta G_pi`, define

`Phi_pi(f,m)=|P2(Yf)-P1(mf)|-P1(f^2)`,

`H_pi(m)=sup_{f in Delta G_pi} Phi_pi(f,m)`.

Enumerate `Q^n` and choose the first vector `hat m` within `tau_n` of the
infimum of

`lambda_R ||m-tilde m||_{n,1}^2+H_pi(m)`.

The edit uses D2 outcomes and D1 covariates, but no D1 treatment or outcome.

## Residual product, truncation and clipping

Let `R_i=T_i-hat pi(X_i)` on D1 and

`D=P1 R_i^2`, `tilde D_R=(v_-/2) vee D`.

The raw R estimate is

`hat beta_R^raw=tilde D_R^{-1} P1[(Y-hat m)R]`.

The reported output is its scalar clipping to `[-3,3]`.

## Public branch and fallback

Run R exactly when `y<x` and `bar t<=eta`.  If the public branch rule does
not select an eligible O or R cell, output zero and then apply the same scalar
clipping.  Ties `x=y` go to O; `bar t=eta` is R-eligible.  The same rule
handles `n=1` and all zero-budget cells.  K1 analyzes only the R-selected
case and its own clipping/failure event.

## Information-flow audit

| Object | D2 | D1 X | D1 T | D1 Y | Public budgets | Forbidden oracle |
|---|---:|---:|---:|---:|---:|---:|
| `hat beta0,hat mu,hat pi` | yes | no | no | no | tolerance/classes | none |
| `tilde m` | through fits | yes | no | no | no | none |
| `H_pi` | Y,X | X | no | no | class | none |
| `hat m` | through objective | yes | no | no | `lambda_R,tau_n` | none |
| residual `R` and `D` | through `hat pi` | yes | yes | no | `v_-` floor | none |
| numerator | fits/edit | yes | yes | yes | no | none |
| branch | no | no | no | no | `x,y,bar t,eta` | no realized risk/error |
| clipping | no | no | no | raw scalar only | `[-3,3]` | none |

The learner never observes `pi0,mu0,m0,beta0`, a near-best comparator,
population norms, realized nuisance errors, or a candidate risk.
