# K3 Assumption and Drift Ledger

## Standing inputs retained

| Input | Source/status | K3 use |
|---|---|---|
| `(a,s,b,t) in [0,1]^4` | frozen Q1 budgets | deterministic algebra |
| `n>=1` | frozen sampling model | `q,h` inequalities |
| `C_rad>0, eta>0` | frozen regularity tuple | public eligibility/fallback constant |
| `beta(P) in [-3,3]` | frozen model/output range | clipping and zero loss |
| O-safe expected-L1 certificate | independently certified O-K2 | O-safe row only |
| R-safe expected-L1 certificate | independently certified R-K1 | R-safe row only |
| public Q1/M1 class pair | frozen quantifier model | per-`Gamma` construction |

## Change counts

```text
new assumptions:                 0
removed assumptions:             0
selector changes:                0
branch estimator changes:        0
threshold retunings:              0
tie-rule changes:                 0
clipping changes:                 0
rate-expression changes:          0
post-data tests/comparisons:       0
new nuisance or oracle inputs:     0
lower-side claims imported:        0
```

The analytic split at `h=delta/2` is not an estimator threshold or an added condition. It is an exhaustive proof decomposition of the existing unsafe region, used to repair a false shortcut while leaving the procedure and target unchanged.

All final constants depend only on the frozen regularity tuple. None depends on `n`, a budget point, a law, a realized fit, or an unobserved nuisance.

