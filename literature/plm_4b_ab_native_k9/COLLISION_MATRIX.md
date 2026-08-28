# Frozen-Field Collision Matrix

The fatal question is not whether another paper uses fuzzy hypotheses.  It is
whether a published theorem, or an immediate theorem-level specialization,
already yields the complete K9 statement:

`fixed arbitrary strict-interior rho + exact common residual variance +
native PLM coefficient + Q1 order + singleton public M1 pair + all n + all
four budgets + expected absolute loss + c_rho ab`.

`Yes` means the source visibly matches the field; `No` means it does not.

| Source | PLM coefficient | expected L1 | constant/equal variance | arbitrary fixed `rho` | singleton public M1 | all `n`/all budgets | exact theorem-level K9 implication |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gu et al. 2606.06368, Thm. A.1 | Yes | Yes | statement does not expose labelwise hard-pair certificate | No | no public proof/coding | statement is all-budget; proof unavailable | No |
| Gu 2607.21541, Prop. 2.3 | Yes | Yes | constant `v` in `[1/3,3]`, but no displayed same-`v` hard pair | No (`B0=3`, variance union) | No; uses `G_{p,s} union B(0,delta)` truth classes | No; `delta<1/3` and dimension/sample restrictions | No |
| Gu 2025 open problem | Yes | not a lower theorem | variance is the identified obstruction | No | No | No | No |
| Jin--Syrgkanis 2402.14264 | No (ATE/ATT/WATE) | chiefly quantile/squared formulations | different treatment model | No | No | No | No |
| Balakrishnan--Kennedy--Wasserman 2305.04116 | No (functional/ECC) | squared-risk presentation | different binary-functional experiment | No | pilot-ball, not Q1 singleton M1 | rate-sequence formulation | No |
| Jin--Mackey--Syrgkanis 2507.02275 | Yes | quantile formulation | distribution-specific treatment-noise regimes | No | No | No | No |
| Jin--Syrgkanis 2512.17341 | general linear functionals | quantile/general formulation | not the frozen PLM variance envelope | No | No | No | No |
| Liu--Mukherjee--Robins 2606.22391 | No (quadratic/ECC focus) | squared/asymptotic | different experiment | No | No | No | No |

## Closest-source forensic finding

Gu (2026), Proposition 2.3 is the dangerous neighbor.  It uses the same PLM
coefficient, bounded observations, constant treatment-residual variance, `2n`
observations and expected absolute loss, and its displayed lower rate contains
the approximation-error product.  The surrounding text expressly attributes
that term to constructions similar to Balakrishnan et al. and Jin et al.

It nevertheless does not state the frozen K9 theorem.  Its public formulation
uses a sparse class union an approximation ball; it restricts approximation
budgets to below `1/3`, imposes dimension/sample conditions, fixes envelope
three, and ranges over a variance interval.  The full text contains no
separate proof of Proposition 2.3 and displays no hard pair that can be
checked for a shared fixed variance, singleton-M1 coding and all-`n` closure.
A lower bound over that larger union does not imply a lower bound over K9's
restricted singleton-public submodel.

## Gate-16 verdict

`PASS — NO DIRECT OR ROUTINE THEOREM-LEVEL COLLISION UNDER THE FROZEN EXACT
FIELD TEST.`

This is a residual-distinction verdict only.  The mechanism is squarely in a
known fuzzy-hypothesis lineage, the rate term is already announced in very
close PLM theorems, and K9 makes no `first`, method-novelty or priority claim.
The collision risk remains `HIGH` for any attempt to sell K9 alone as a paper.
