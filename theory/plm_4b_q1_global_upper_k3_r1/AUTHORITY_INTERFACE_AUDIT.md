# Authority Interface Audit

## Compared authorities

- R3: `FROZEN_SYMBOLIC_CONSTANT_ESTIMATOR.md`.
- O-K2: `FROZEN_O_ESTIMATOR.md` and `FROZEN_TARGET.md`.
- R-K1: `FROZEN_R_ESTIMATOR.md` and `FROZEN_TARGET.md`.
- Correction: `AUTHORITATIVE_ESTIMATOR.md`.

The specified authority hashes match the PI record.

## O-safe literal interface

All three relevant files define

```text
h_n=sqrt(log(en)/n),
bar_s=C_rad(s vee h_n),
x=a+s, y=b+t,
O-safe iff x<=y and bar_s<=eta.
```

They also assign `x=y` to O and make `bar_s=eta` eligible. The correction invokes the already certified O estimator by reference; it does not reproduce or alter its M1 representation, `rho_n`, `tau_n`, `d_pi`, `lambda_O`, denominator floor, optimization failure rule, raw output, or clipping.

Verdict: `EXACT O-SAFE PREDICATE AND BRANCH INTERFACE MATCH`.

The O-K2 certificate may therefore be imported only on this cell:

```text
sup_{P in P(Gamma)} E_P|hat_beta_O-beta(P)|
 <= C_O(q+T_mu),
T_mu=ay+x^2.
```

## R-safe literal interface

All three relevant files define

```text
h_n=sqrt(log(en)/n),
bar_t=C_rad(t vee h_n),
x=a+s, y=b+t,
R-safe iff y<x and bar_t<=eta.
```

They assign the tie to O and make `bar_t=eta` R-eligible. The correction invokes the certified R estimator by reference; it changes none of its M1 representation, split, `rho_n`, `tau_n`, `d_all`, `lambda_R`, vector edit, denominator floor, raw residual product, or clipping.

Verdict: `EXACT R-SAFE PREDICATE AND BRANCH INTERFACE MATCH`.

The R-K1 certificate may therefore be imported only on this cell:

```text
sup_{P in P(Gamma)} E_P|hat_beta_R-beta(P)|
 <= C_R(q+T_pi),
T_pi=bx+y^2.
```

## Borel/public information interface

The O-K2 and R-K1 packages provide Borel branch maps under M1. The two safe indicators are constants as functions of the sample because they use only `n,a,s,b,t,C_rad,eta`. Zero fallback is constant and clipping is continuous. Once the partition is proved, their piecewise composition is Borel for every fixed public `Gamma` and is selected before `P`.

## Mismatch search

No other predicate, constant, tolerance, branch, floor, fallback, clipping, or M1 mismatch was found. The only identified drift is the original K3 substitution of additive radii; it is absent from every K3-R1 interface.

