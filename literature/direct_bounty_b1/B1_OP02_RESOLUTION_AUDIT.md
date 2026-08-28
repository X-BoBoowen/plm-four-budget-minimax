# B1-OP02 Resolution Audit

## Verdict

`PARTIALLY RESOLVED — SOURCE-EXACT RESIDUAL GAP EXISTS`

The lineage is not eligible for selection in this phase because the official
loss convention is not source-stable enough to freeze a unique residual
parent without editorial reinterpretation.

## Source-exact question and the loss-convention defect

Official Eq. (8), visually checked on PDF p. 4, defines

`m(n,delta_pi,delta_mu) = sup_F inf_hatθ sup_P E_{P^{2n}}[|hatθ-theta(P)|^2]`.

The displayed Theorem 1 on the same page nevertheless uses a parametric
`n^{-1/2}` baseline. Gu et al. 2026 Appendix A.1 Eq. (A.2), visually checked on
PDF p. 19, changes the loss to `E|hatθ-theta(P)|` and does not identify this as
an erratum. No source-authoritative correction was found. The audit therefore
reports both the literal and apparent-intended interfaces; it does not silently
replace one with the other.

## 18-field comparison

| Field | Official interface (Gu 2025) | Newest proved interfaces | Exact residual |
|---|---|---|---|
| 1. learner/algorithm | Any estimator using `2n` samples and potential black-box models `G_mu,G_pi` | SADE/minimax balancing plus DML; Jin--Syrgkanis lower-bound framework | A matching estimator/lower bound for the full two-nuisance budgets, after an authoritative loss convention is fixed |
| 2. observations | `2n` i.i.d. triples `(X,T,Y)` | Same basic sample type | Same |
| 3. privacy/sampling | No privacy; i.i.d. semiparametric experiment | Same | Same |
| 4. adversarial/stochastic | Worst case over function classes/distributions, i.i.d. sampling within each distribution | Same minimax spirit | Same quantifier order must be preserved |
| 5. instance class | PLM, `X~Unif([0,1]^d)`, bounded functions/variables, treatment residual conditional variance at least `1/3` | Gu main theorem: general bounded PLM but propensity unrestricted; Appendix A.1: both classes learnable and conditional variance fixed to a constant for the risk bounds | Full official two-class family, not only the unlearnable-propensity regime |
| 6. dimension/action/support | General `d`; no sparsity assumption | Matching lower example may use sparse linear classes; that is a hard subclass, not an assumption on the upper theorem | General source class |
| 7. target | Scalar homogeneous coefficient `beta` | Same | Same |
| 8. metric | Literal squared error in Eq. (8) | Absolute error in Gu 2026 Eqs. (3.3)/(A.2); Jin--Syrgkanis uses its own general risk conventions | Fatal source ambiguity: squared versus absolute/root risk |
| 9. accuracy/confidence | Expected minimax risk | Gu supplies high-probability oracle inequality and expected minimax rates; Jin--Syrgkanis lower rates | Must be stated under one exact loss and expectation convention |
| 10. upper dependence | `n^-1/2 + (delta_mu^appr+delta_mu^stoc)(delta_pi^appr+delta_pi^stoc)` | Full Appendix A.1 upper is the minimum of `delta_mu^appr+(delta_mu^stoc)^2` and the DML product, plus `n^-1/2` | Still above the known lower expression in mixed learnable regimes |
| 11. lower dependence | `n^-1/2 + [delta_mu^appr+(delta_mu^stoc)^2][delta_pi^appr+(delta_pi^stoc)^2]` | Gu main regime matches `n^-1/2+delta_mu^appr+(delta_mu^stoc)^2`; Appendix A.1 lower adds the product of squared-budget terms and `[delta_mu^stoc wedge delta_pi^stoc]^2`; Jin--Syrgkanis supplies general radius-product lower bounds | Full four-budget upper/lower remain nonmatching under the 2026 absolute-loss formalization |
| 12. computation | Potential black-box access; no explicit runtime target in minimax definition | SADE uses an empirical minimax program; paper describes gradient descent-ascent implementation | Computational feasibility exists, but does not fix statistical matching |
| 13. observable/oracle quantities | Estimator may use black-box classes tailored to the function classes and error budgets | Gu's estimator does not need the fixed-class error budgets, but model selection over classes does; minimax definition grants tailored black boxes | No additional hidden nuisance truth may be given |
| 14. uniqueness/nondegeneracy | Conditional treatment variance bounded below | Gu main theorem uses positive unconditional residual variance; lower formalization fixes conditional variance; Appendix retains a fixed conditional variance | Variance condition is close but not text-identical across all statements |
| 15. requested result | Matching upper/lower for all four budgets | Matching only when propensity cannot be consistently estimated; full Appendix explicitly says nonmatching | Full learnable-two-nuisance characterization |
| 16. newest proved result | N/A | Thm. 3.1 solves one regime; Thm. A.1 gives the tightest current two-nuisance bracket; Jin--Syrgkanis sharpens general lower theory | Not a complete source resolution |
| 17. residual gap | N/A | Mixed approximation/stochastic regimes between the Appendix A.1 upper minimum and lower composite expression | Requires a source-authoritative loss choice before a formulation can be frozen |
| 18. scientific importance | Whether black-box DML is optimally tuned and how nuisance variance propagates | Main unlearnable-propensity result already changes tuning to undersmoothing | Substantive if the full four-budget rate is fixed; editorial loss reconciliation alone is below paper floor |

## What is resolved

Gu et al. Thm. 3.1 (pp. 15–16) gives a matching absolute-error minimax rate
`n^{-1/2}+delta_mu^appr+(delta_mu^stoc)^2` when the propensity/auxiliary
function is unrestricted and cannot be uniformly consistently estimated. This
is a genuine resolution of that regime. It cannot be multiplied into the
learnable-propensity setting: Appendix A.1 explicitly provides only a
nonmatching bracket for both nuisance classes.

Jin--Syrgkanis gives a broad sharp lower-bound theory and a PLM
instantiation, but its nuisance-radius interface does not output the matching
four separate approximation/stochastic-budget formula requested by the
official source.

## Why this lineage is not selected

There is a scientifically meaningful intended residual, but this phase is
source-exact. A future formulation would first have to choose between literal
squared risk and apparent-intended absolute/root risk, which is an editorial
repair not authorized by the source. If one merely translates moments or
repairs the notation, the result is below the ICLR paper floor; if one instead
attacks the substantive full-budget absolute-risk bracket, that is no longer a
literal source-exact formulation until an authoritative correction exists.

## Collision conclusion

No inspected primary theorem closes Gu 2026 Appendix A.1's full-budget
bracket. This is not a novelty claim. The selection failure is independently
caused by the loss-interface instability.
