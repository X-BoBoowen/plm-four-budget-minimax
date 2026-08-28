# H8 — O lower certificate

## Claim under audit

For every `n>=1` and budgets, the native outer Q1 risk is at least `c_{O,rho} t(a wedge t)`. The nonparametric witness keeps a common propensity dictionary, removes an outcome perturbation across labels, and hides a target gap proportional to `t(a wedge t)`.

## Quantifiers, assumptions, and dependencies

Nonparametric branch: `n>=16`, `t^2>=q`, and `t(a wedge t)>0`; other cases use H6 by a maximum. One finite public pair is fixed before label/coordinate/sign. Dependencies: the channel in (C.6), finite-class bound, common reference, two Gram routes, mixture testing.

## Locations and sources

- Candidate/Master Appendix D, pp. 20–21, equations (D.1)–(D.15), label `app:o`.
- Closest lower-bound sources are supplied for attribution; the stated channel is audited as a native proof.

## Step-by-step audit checklist

- [ ] Enumerate all six conditional atoms in (D.4) and verify positivity/normalization.
- [ ] Verify PLM equations, exact variance, envelopes, and equality of the observable moment (D.5).
- [ ] Confirm the one public pair (D.6) is label-independent and meets both approximation and all-radii stochastic budgets.
- [ ] Re-derive common reference (D.8)–(D.9).
- [ ] Check the cancellation producing `h_1=b_u/a_u`; rederive both Gram routes and bounds in (D.11)–(D.12).
- [ ] Recompute mixture chi-square, TV, target separation, and the one-eighth testing factor.
- [ ] Verify all-n/zero closure and Q1 operator order.
- [ ] Confirm this is not obtained merely by renaming the P witness within one fixed experiment.

## Boundary cases and likely failure points

Check `a=0`, `t=0`, `a=t`, `t^2=q`, `n=16`, and `v_+ = v_-`. Likely failures are a missed outcome factor in the label-one Gram computation, a label-dependent pair, or an invalid common-reference equality.

## Falsifier / exact checks

Run the O exact-identity script and independently multiply raw masses before simplifying likelihood ratios. Try perturbing `Delta` away from `gamma eta/(v_0+gamma^2)` to see which identities fail.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model/envelope/variance |  |  |  |  |
| Public budgets |  |  |  |  |
| Common reference and Gram |  |  |  |  |
| TV/testing/Q1 |  |  |  |  |
| All-n closure |  |  |  |  |

## Auditor questions


