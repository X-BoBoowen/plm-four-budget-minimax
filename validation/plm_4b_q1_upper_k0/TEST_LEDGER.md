# K0 Validation Ledger

No Monte Carlo or search non-hit is used as evidence.

| Check | Exact method | Result |
|---|---|---|
| comparator identity | symbolic expansion of `P2Yf-P1m0f` | three centered/fixed multiplier terms, no omitted product |
| calibration identity | direct subtraction of the two two-sample moments | equation (12) in `PRIMARY_PROOF.md` |
| objective tolerance | deterministic approximate-minimizer inequality | `tau` and `sqrt(tau/lambda)` retained |
| denominator expansion | exact `e_pi=h_pi+r_pi` expansion | represented square + fixed cross + fixed square |
| random-index dominance | `|Z(hat f)|<=sup_H|Z(f)|` | exact selection-amplification exclusion |
| tail integral | analytic integration of `sqrt(z/n)` and `z/(n bar t)` | no additional deterministic rate |

All checks are analytic certificates.  No executable validation artifact was
needed.

