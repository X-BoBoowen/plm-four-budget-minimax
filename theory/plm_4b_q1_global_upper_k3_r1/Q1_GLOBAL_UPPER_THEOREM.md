# Corrected Q1 Global Expected-L1 Upper Theorem

## Theorem

Fix `n>=1`, budgets `(a,s,b,t) in [0,1]^4`, and a legal public M1 class pair `Gamma`. Under exactly the standing O-K2/R-K1 regularity assumptions, the authoritative max-radius estimator satisfies

```text
sup_{P in P(Gamma)}E_P|hat_beta_Gamma-beta(P)|
 <= C_*(q+X),
```

where

```text
q=n^{-1/2},
X=(a+s^2)(b+t^2)+(s min t)^2+t(a min t)+s(b min s),
```

and `C_*` depends only on the frozen regularity tuple.

Consequently,

```text
R_n^pair(a,s,b,t)
=sup_{Gamma in C_M1(a,s,b,t)}
  inf_{delta_Gamma Borel}
  sup_{P in P(Gamma)}E_P|delta_Gamma-beta(P)|
<=C_*(q+X).
```

## Borel estimator

For fixed public `Gamma`, let `f_O,Gamma` and `f_R,Gamma` be the certified Borel branch maps. Define public indicators

```text
I_O=1{x<=y, C_rad(s vee h_n)<=eta},
I_R=1{y<x, C_rad(t vee h_n)<=eta}.
```

They are constants as functions of the sample, and the partition proof gives `I_O I_R=0`. The pre-clipped map

```text
g_Gamma=I_O f_O,Gamma+I_R f_R,Gamma
```

is Borel and equals zero when neither indicator is one. Continuous projection to `[-3,3]` preserves Borelness and cannot increase loss relative to `beta(P) in [-3,3]`. The selector reads no nuisance, fitted error, denominator quality, candidate output, risk, or law.

## Four-cell assembly

Let

```text
C_br=max(C_O,C_R),
delta=eta/C_rad,
C_fb=12delta^{-2},
C_*=max(48C_br,C_fb).
```

| Cell | Estimator | Certified/fallback input | Algebra | Final risk |
|---|---|---|---|---|
| `x<=y`, `C_rad(s vee h)<=eta` | O | `C_O(q+T_mu)` | `T_mu<=2W<=48X` | `<=48C_br(q+X)` |
| `y<x`, `C_rad(t vee h)<=eta` | R | `C_R(q+T_pi)` | `T_pi<=2W<=48X` | `<=48C_br(q+X)` |
| `x<=y`, `C_rad(s vee h)>eta` | zero | loss `<=3` | direct max-radius fallback | `<=C_fb(q+X)` |
| `y<x`, `C_rad(t vee h)>eta` | zero | loss `<=3` | mirror max-radius fallback | `<=C_fb(q+X)` |

These cells are disjoint and exhaustive, so the fixed-`Gamma` inequality follows.

## Q1 quantifier lift

For each fixed public `Gamma`, the displayed `hat_beta_Gamma` is a legal Borel competitor selected before `P`. Therefore

```text
inf_{delta_Gamma Borel}sup_{P in P(Gamma)}risk_P(delta_Gamma)
 <=sup_{P in P(Gamma)}risk_P(hat_beta_Gamma)
 <=C_*(q+X).
```

The right side is uniform across legal pairs with the same budgets. Taking the outer `sup_Gamma` proves the stated Q1 inequality. No common cross-pair estimator is constructed and no `sup/inf` exchange occurs.

## Scope

This re-certifies only the authoritative max-radius upper. It does not certify the original additive K3 estimator, a lower bound, variance embedding, matching characterization, novelty, Candidate-C1, or a manuscript.

