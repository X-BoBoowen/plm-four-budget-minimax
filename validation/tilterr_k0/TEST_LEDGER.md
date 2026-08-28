# TILTERR-K0 validation ledger

## Why no program was written

The decisive checks are symbolic identities valid for arbitrary dimension and
measures.  A floating-point plot or tail grid would be weaker than the exact
completed square, exact Gaussian moment, and monotone likelihood inequalities.
No enumerator or numerical solver was needed.

## Analytic test suite

| Test | Expected | Result | Evidence |
|---|---|---|---|
| Completed-square coefficients | `a/sigma^2=1/t`, `at/sigma^2=1` | Pass | exact algebra |
| Density normalizer | `M_sigma(v/t)=Z_v exp(sigma^2||v||^2/(2t^2))` | Pass | Gaussian MGF |
| Delta-base target score | `-x/sigma^2` | Pass only for `v/t` | exact cancellation |
| Frozen zero-error residual | `-a v` | Pass | direct subtraction |
| `v=0` | likelihood ratio and condition factors equal one | Pass | substitution |
| `sigma downarrow 0` | `t->1,a->0` | Pass | limit |
| `sigma uparrow 1` | finite-`r` factor diverges for `v!=0` | Pass | exponent limit |
| Tail bump base norm | exactly one | Pass | definition of `A_R` |
| Tail amplification | at least `exp(theta R-sigma^2theta^2/2)` | Pass | monotonicity |
| Smooth/gradient field | `e_R=phi_R'`, both smooth | Pass | compact bump primitive |
| Sampling theorem premise | target-forward score error required | Pass; frozen map fails | theorem field audit |

All results are `EXACT PROOF` or `SOURCE THEOREM`.  There is no heuristic or
floating-point theorem evidence, no solver failure, and no search non-hit used
as a certificate.

