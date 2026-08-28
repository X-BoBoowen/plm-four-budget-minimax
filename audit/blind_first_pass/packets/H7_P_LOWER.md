# H7 — P lower certificate

## Claim under audit

For every `n>=1` and budgets, the native outer Q1 risk is at least `c_{P,rho} s(b wedge s)`. On the nonparametric branch a finite public pair contains an outcome-resolution dictionary while the propensity class is `{0}`; two signed-mixture labels have target gap proportional to `s(b wedge s)` and total variation below `1/2`.

## Quantifiers, assumptions, and dependencies

Nonparametric branch: `n>=16`, `s^2>=q`, and `s(b wedge s)>0`; remaining cases use H6 by a maximum. The public pair is fixed before label/coordinate/sign. Dependencies: the three-point treatment channel, finite-class complexity, common reference, two independent Gram calculations, exact mixture identity, and expected-loss testing.

## Locations and sources

- Candidate/Master Appendix C, pp. 17–19, equations (C.10)–(C.21), labels `app:p-raw` through `app:p-testing`.
- External works in `source_material/` provide ancestry for fuzzy testing, not this native construction.

## Step-by-step audit checklist

- [ ] Verify the three-point treatment masses and both binary outcome channels are positive and normalized.
- [ ] Verify both labels are exact PLMs with variance `v_-`, envelopes, and the displayed target gap.
- [ ] Check the single public pair is label-independent and satisfies approximation and all-radii stochastic budgets.
- [ ] Re-derive common-reference identity (C.15) atom by atom.
- [ ] Derive both likelihood and raw-mass Gram routes (C.17)–(C.19), including centering and cross-coordinate orthogonality.
- [ ] Recompute finite mixture chi-square (C.20), TV triangle, and expected-loss constant.
- [ ] Verify order: Bayes average inside one fixed pair, learner infimum, then outer pair supremum.
- [ ] Check the `s^2<q`, `n<16`, and zero branches use a maximum with H6 rather than adding Bayes risks.

## Boundary cases and likely failure points

Check `s=0`, `b=0`, `s=b`, `s^2=q`, `n=16`, singleton variance intervals, and exponential public dictionaries. Likely failures are a label-dependent public class, an incorrect local-complexity normalization, a noncommon mixture reference, or addition across hard pairs.

## Falsifier / exact checks

Run the P exact-identity script in the reproduction package. Independently enumerate raw atoms for a small finite Walsh cube and verify model residuals, common-reference equality, Gram entries, and target gap.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model/envelope/variance |  |  |  |  |
| Public budgets |  |  |  |  |
| Common reference and Gram |  |  |  |  |
| TV/testing/Q1 |  |  |  |  |
| All-n closure |  |  |  |  |

## Auditor questions


