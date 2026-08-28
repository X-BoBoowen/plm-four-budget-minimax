# Frozen Scalar Experiment

Frozen at: `2026-08-24T15:09:51.1611266+08:00`

Status: `FROZEN BEFORE K1 DERIVATION`

## Fixed parameter domain

Fix `rho=(B_0,v_-,v_+,c_rad)` with

- `B_0>=3`;
- `0<v_-<=v_+`;
- `v_-<B_0^2` (strict interior at the chosen variance);
- `c_rad>0`.

For this scalar witness set `v_0:=v_-`.  The experiment must work for every integer `n>=1` with total sample size `N=2n`.

## Raw law to be audited

For `omega in {-1,+1}` and a positive scale `d_rho^star` depending only on fixed `rho`, set

- covariate `X=x_0` almost surely;
- public classes `G_mu=G_pi={0}`;
- `T` equal to `-sqrt(v_0)` or `+sqrt(v_0)` with probability `1/2` each;
- `delta_n=d_rho^star/sqrt(n)` and `beta_omega=theta_omega=omega delta_n`;
- conditional sign `R in {-1,+1}` with
  `P_omega(R=r | T=t)=1/2+r theta_omega t/B_0`;
- outcome `Y=(B_0/2)R`;
- treatment residual `u=T` and outcome residual `epsilon=Y-theta_omega T`.

The four raw atoms, rather than clipped targets or estimator post-processing, are the legal object to certify.

## Candidate under test, not a frozen conclusion

The authorized candidate is

`d_rho^star=min{3, B_0/16, B_0/(16 sqrt(v_0))}`.

K1 must not presume this is sufficient.  It may adopt a smaller strictly positive fixed-rho cap only if a raw-law obligation forces it, and must record the scientific effect.  It may not shrink the stated rho domain silently.

## Frozen comparison

The old source used `d_rho=min{B_0/16,B_0/(16 sqrt(v_0))}`.  At `B_0=64`, `v_0=1`, `n=1`, it gives `d_rho=4` and therefore `|beta_omega|=4`, outside `[-3,3]`.

## No theorem drift

The rate target remains a positive fixed-rho multiple of `n^{-1/2}`.  Learner access, public classes, PLM structure, fixed-variance model, and P/O/M/ab definitions may not change.
