# K3-R1 Assumption and Drift Ledger

## Standing inputs

| Input | Status | Use |
|---|---|---|
| `(a,s,b,t) in [0,1]^4`, `n>=1` | frozen Q1 | public partition and algebra |
| M1 public class representation | frozen R3/O-K2/R-K1 | Borel branch maps |
| `C_rad`, `eta`, regularity tuple | frozen DAG | max radii and constants |
| `beta(P) in [-3,3]` | frozen model | clipping/fallback loss |
| O-K2 expected-L1 theorem | independently certified | exact O-safe only |
| R-K1 expected-L1 theorem | independently certified | exact R-safe only |

## Change counts

```text
new assumptions:                 0
removed assumptions:             0
branch estimator changes:        0
authoritative selector changes:  0
constant retunings:               0
tolerance/floor changes:          0
tie/safe-equality changes:        0
fallback/clipping changes:        0
loss/rate changes:                0
post-data tests:                  0
new nuisance/oracle inputs:       0
lower-side imports:               0
```

K3-R1 corrects the historical transcription to the already authoritative max-radius estimator; it does not propose a new selector. The original K3 additive estimator remains rejected rather than reinterpreted.

Every theorem constant depends only on the frozen regularity tuple. None depends on `n`, budgets, a class pair, law, sample, or unknown nuisance.

