# H10 — Common-stochastic `M=(s wedge t)^2` lower certificate

## Claim under audit

For all `n>=1` and budgets, `R>=c_{M,rho}(s wedge t)^2`. The nonparametric witness has both nuisance truths inside one pair of finite public dictionaries, zero approximation error, and a target gap proportional to the square of the common stochastic scale.

## Quantifiers, assumptions, and dependencies

Nonparametric branch: `n>=16`, `w=s wedge t>0`, and `w^2>=q`; other cases use H6 by a maximum. The public pair is common to all latent directions and labels. Dependencies: raw laws, separate budget certificates for each class, common reference, two Gram routes, mixture testing.

## Locations and sources

- Candidate/Master Appendix F, pp. 23–24, equations (F.1)–(F.15), label `app:m`.
- This proof is audited as native; primary neighboring works are provided for attribution only.

## Step-by-step audit checklist

- [ ] Verify raw laws, exact PLM membership, variance, and envelopes.
- [ ] Verify both truths are in the public pair (F.4), with zero approximation error.
- [ ] Prove outcome and propensity stochastic budgets separately in (F.6) and (F.7); do not infer both from `w=min(s,t)` alone.
- [ ] Re-derive common-reference identity (F.8), likelihood coefficients, raw Gram energies, and Walsh cross terms.
- [ ] Recompute mixture distance, target gap, testing constant, and Q1 placement.
- [ ] Check all-n, zero, equality, and imbalanced-budget branches.

## Boundary cases and likely failure points

Check `s<t`, `t<s`, `s=t`, one budget zero, `w^2=q`, `n=16`, and small `m_rho`. Likely failures are using the wrong denominator (`s` versus `t`) in a complexity certificate or a public pair that changes with the label.

## Falsifier / exact checks

Run the M exact-identity and raw-law falsifier scripts. Independently test the two budget inequalities on extreme ratios `s/t` and `t/s`.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model and public pair |  |  |  |  |
| Separate stochastic budgets |  |  |  |  |
| Common reference/Gram |  |  |  |  |
| Testing and all-n closure |  |  |  |  |

## Auditor questions


