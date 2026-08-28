# H6 — Parametric q lower certificate

## Claim under audit

For every declared budget cell and `n>=1`, a fixed singleton public pair supports a two-point experiment with target gap `2d_rho/sqrt(n)` and cross-label total variation below `1/4`, implying `R>=c_{q,rho} n^{-1/2}` with `c_{q,rho}=3d_rho/8`.

## Quantifiers, assumptions, and dependencies

The public pair is fixed before the label. `X` is constant, both nuisances and classes are zero, `T=+/-sqrt(v_0)`, and a binary outcome channel varies only `beta`. Dependencies: expected-loss testing (C.1), chi-square/TV (C.2), and exact product likelihood calculation.

## Locations and sources

- Candidate/Master Appendix C, pp. 16–17, equations (C.1)–(C.9), labels `lem:testing-tools`, `app:q-lower`.
- Testing inequalities are proved locally; compare primary lower-bound sources in `source_material/` for attribution only.

## Step-by-step audit checklist

- [ ] Verify outcome probabilities, conditional mean, centered residual, envelopes, and exact variance.
- [ ] Derive the four raw atom masses and likelihood ratio `1+/-h`.
- [ ] Compute `K_q`, the N-fold chi-square bound, and both TV conversions.
- [ ] Apply expected-absolute-loss testing with the exact target separation and constants.
- [ ] Verify singleton classes satisfy every declared upper budget, including zeros.
- [ ] Verify the same public pair works before the label and for all budget cells.

## Boundary cases and likely failure points

Check `n=1`, `v_0` near either fixed boundary, and the distinction between `N=2n` and `q=n^{-1/2}`. Likely failures are a factor-two testing constant, invalid probabilities, or treating a budget upper bound as an equality.

## Falsifier / exact checks

Enumerate the four atoms for small `n`; verify normalization, likelihood ratios, chi-square, and target gap using exact rationals where parameters are rational.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model membership |  |  |  |  |
| Likelihood/TV |  |  |  |  |
| Testing constant |  |  |  |  |
| All-budget Q1 placement |  |  |  |  |

## Auditor questions


