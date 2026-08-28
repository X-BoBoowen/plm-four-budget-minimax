# R2 Counterexample Audit

## Registered attack surfaces

The audit attacks only the frozen TAME-only selector, fallback, tuning, and
branch definitions. It does not search for new lower families.

## R1 singleton family

For `(a,s,b,t)=(n^-1/4,0,1/2,0)`, one has `x=n^-1/4<=y=1/2` and, for all
sufficiently large `n`, `bar_s=4sqrt(log(en)/n)<=1/64`. R2 therefore selects
O. D is absent.

With `G_mu={0}`, the O objective has finite value only under
`P_n(Ta)=1`. If the inference sample contains at least one `T=4/3`, the
strongly convex constrained objective has a finite minimizer and the output
is exactly one because `Y=T` and `hat_mu=0`. If every `T` is zero, the source
fallback sets `a=0`; this event has probability `4^-n`. Thus

\[
E|\widehat\beta_O-1|\le4^{-n},
\]

which is dominated by the registered `O(n^-1/4)` target. No normalization
ratio in the tuning is zero.

## Boundary attacks

- **All-zero budgets:** O is selected; repaired radius and public tuning are
  positive because `h_n>0`.
- **O/R tie:** the frozen `x<=y` convention selects O deterministically.
- **Large `s`, small `t`:** O radius failure is absorbed by `P` or `q`; if R
  is selected, its reference radius is small.
- **Large `t`, small `s`:** the independent R fallback argument uses `O` or
  `q`.
- **Log-triggered radius:** `h_n^2<=2q` certifies fallback.
- **P1 and mirror faces:** selector follows the total budgets and never
  accesses the unknown approximation direction.

## Evidence boundary

The exact validation program checks these algebraic statements. It cannot
certify the O/R oracle inequalities. No exact counterexample to the frozen
selector or fallback was found, but this non-hit is not theorem evidence.

## Verdict

`NO CERTIFIED SELECTOR OR FALLBACK COUNTEREXAMPLE; TERMINAL C IS NOT TRIGGERED`.

