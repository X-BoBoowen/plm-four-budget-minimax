# R2 Assumption Ledger

| Item | Native/source status | R2 use | Materiality verdict |
|---|---|---|---|
| bounded `X,T,Y,beta,mu,pi` | Appendix native | retained | none |
| bounded `u,epsilon` with one larger fixed constant | follows from Appendix observable bounds | retained in concentration | none; numerical constant only |
| constant conditional treatment-residual variance | Appendix native | joint curvature and denominator | none |
| `G_mu,G_pi` public tailored witnesses | Appendix text allows potential tailored black-box models | branch/reference input | none |
| all-radii localized complexity | Appendix native | initial fits and HCS | none |
| small TAME reference radius | source theorem | handled by fallback | none |
| pointwise measurability/separability | not explicit in Appendix | makes suprema ordinary random variables | foundational convention; may narrow pathological classes |
| Borel approximate-ERM/adversarial oracle | implicit in source argmins, not formalized | defines estimator | foundational convention; exact materiality unresolved |
| exact constants `C0=4, eta=1/64, K_fit=64` | R2 freeze | exact estimator | proof obligation, not an assumption |
| Theorem 3.1 generic oracle statement | primary-source statement | Layer S only | cannot replace Layer I |

## Controlling conclusion

No new statistical smoothness, convexity, star-shapedness, closure, or
identifiability assumption was introduced. The only interface issue is
measurable optimization for arbitrary set-valued classes. Because Terminal B
already follows from the incomplete independent constant-level proof, R2 does
not classify that interface alone as a Terminal-D material scientific change.
It remains a mandatory formalization item.

