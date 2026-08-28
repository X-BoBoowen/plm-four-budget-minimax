# R5-P04 Frozen Proof Probe

**Freeze time:** `2026-08-11T19:28:03.6178418+08:00`  
**Observed result:** `NO`

## B1 obligation

Expand the two sides of the conditional-expectation identity and cancel the
cross term using the tower property. Specialize to the two-domain gate and
obtain exactly `t^2/2`.

## B2 obligation

First minimize `(1-at)^2+μa^2` over `a`. Set `x=t^2∈[0,1]`; prove the reduced
objective is convex in `x`, locate its stationary point, and use derivative
signs at 0 and 1 to prove all three regimes including equalities.

## Required outputs

For every rational case: `μ`, `λ`, lower threshold, upper threshold, predicted
regime, exact candidate `x` when rational, exact objective comparisons at all
eligible candidates, derivative signs, and residual status. Irrational square
roots may be bracketed by certified rational inequalities; a float is never an
exact certificate.

