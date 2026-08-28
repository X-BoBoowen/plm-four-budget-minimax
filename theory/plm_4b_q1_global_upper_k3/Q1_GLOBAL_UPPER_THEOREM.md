# Q1 Global Expected-L1 Upper Theorem

## Theorem

Fix `n>=1`, budgets `(a,s,b,t) in [0,1]^4`, and a legal public Q1/M1 class pair `Gamma`. Under exactly the standing regularity assumptions of the certified O-K2 and R-K1 packages, the frozen global estimator satisfies

```text
sup_{P in P(Gamma)} E_P |hat_beta_Gamma-beta(P)|
 <= C_* {n^{-1/2}+X(a,s,b,t)},
```

where

```text
X=(a+s^2)(b+t^2)+(s min t)^2+t(a min t)+s(b min s),
```

and `C_*` depends only on the frozen regularity tuple.

Consequently,

```text
R_n^pair(a,s,b,t)
=sup_{Gamma in C_M1(a,s,b,t)}
   inf_{delta_Gamma Borel}
   sup_{P in P(Gamma)} E_P|delta_Gamma-beta(P)|
<=C_*{n^{-1/2}+X(a,s,b,t)}.
```

## Four-cell assembly

Let `C_br=max(C_O,C_R)`, `delta=eta/C_rad`, and

```text
C_fb=max(24 delta^{-2},48 eta^{-2}),
C_*=max(48 C_br,C_fb).
```

| Cell | Estimator | Imported/fallback bound | Algebra | Final bound |
|---|---|---|---|---|
| `x<=y, bar_s<=eta` | clipped O | `C_O(q+T_mu)` | `T_mu<=2W<=48X` | `<=48C_br(q+X)` |
| `y<x, bar_t<=eta` | clipped R | `C_R(q+T_pi)` | `T_pi<=2W<=48X` | `<=48C_br(q+X)` |
| `x<=y, bar_s>eta` | zero | `<=3` | repaired exhaustive fallback split | `<=C_fb(q+X)` |
| `y<x, bar_t>eta` | zero | `<=3` | mirror repaired split | `<=C_fb(q+X)` |

The partition proof makes these rows disjoint and exhaustive. Thus the displayed pointwise-in-`Gamma` risk inequality holds for every legal law. If a legal class is empty, its universal row is vacuous and causes no exception.

## Q1 quantifier lift

For each fixed public `Gamma`, `BOREL_GLOBAL_ESTIMATOR.md` explicitly supplies a legal Borel map `hat_beta_Gamma` before `P` is selected. Therefore

```text
inf_{delta_Gamma Borel} sup_{P in P(Gamma)} risk_P(delta_Gamma)
 <= sup_{P in P(Gamma)} risk_P(hat_beta_Gamma)
 <= C_*(q+X).
```

The right side is independent of the identity of `Gamma` once its public budgets are fixed. Taking `sup_Gamma` preserves it. At no point is

```text
sup_Gamma inf_{delta_Gamma}
```

replaced by `inf_delta sup_Gamma`, and no common estimator across different class pairs is asserted.

## Scope

This theorem certifies only the frozen upper side. It does not supply or import a lower bound, matching characterization, variance embedding, novelty conclusion, or paper revision.

