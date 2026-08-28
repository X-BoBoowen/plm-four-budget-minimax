# K1 Validation Test Ledger

Validation is arithmetic support only; the analytic proof controls the
terminal.

| Test | Construction | Expected result | Observed result | Evidentiary role |
|---|---|---|---|---|
| known safe | dyadic `b,t,x`, `y=b+t<x`, `r=max(t,q)` | finite normalized dangerous ratio | pass | sanity |
| zero treatment radius | `t=0`, so `r=q>0` in rational proxy | no division by zero | pass | boundary sanity |
| zero approximation | `b=0` | Z03 vanishes | pass | boundary sanity |
| cap active | `d=min{1,x+y+r}=1` | ratio remains finite | pass; worst row cap-active | diagnostic |
| cap inactive | `d=x+y+r<1` | ratio remains finite | pass | diagnostic |
| near tie | `y<x` on adjacent dyadic values | no `1/(x-y)` factor | pass | diagnostic |
| exact arithmetic | Python `Fraction` throughout | no floating rounding | pass | implementation audit |
| analytic override | prove (A9)--(A10) independently | grid non-hit not used | pass | terminal evidence |

The exact grid contained 11,022 legal tuples.  Full summary is recorded in
`outputs/BUDGET_GRID_SUMMARY.md`.  No solver or floating-point result was
used.
