# K2 Validation Test Ledger

Status: `DIAGNOSTIC ONLY; ANALYTIC PROOFS CONTROL`.

| Test | Expected | Observed | Interpretation |
|---|---|---|---|
| known feasible rational pivot | exact `P_1(Ta)=1` | `1` | pass |
| all-zero treatment | empty hyperplane | `EMPTY` | pass; registered fallback case |
| active floor | projection distance no larger than raw denominator error | `1/4 <= 13/20` | pass |
| irrational `n=1` thought test | naive rational intersection empty; pivot solution irrational | analytic equality | confirms old shorthand defect |
| dangerous-rate grid | search for finite-grid contradiction | none in 180 points | non-hit; not proof |

The raw diagnostic output is in
`outputs/falsifier_diagnostics.txt`.  No solver failure or grid non-hit is
interpreted as mathematical validity.

