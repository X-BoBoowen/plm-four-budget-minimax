# H9 — Approximation-product ab lower certificate

## Claim under audit

For all `n>=1` and budgets, `R>=c_{ab,rho} ab`, where the nonparametric branch uses public singleton classes `{0}`, off-class Walsh-indexed truths, and target gap `m_rho ab/(1024 v_0)`. The manuscript's branch constant is `3m_rho/(16384v_0)` before all-n minimization.

## Quantifiers, assumptions, and dependencies

Nonparametric branch: `n>=16`, `a^2+b^2>=q`, and `ab>0`. Other cases use H6 by a maximum. The public singleton pair is fixed before the latent label/direction. Dependencies: raw six-atom laws, common reference, exact Gram/mixing identity, testing.

## Locations and sources

- Candidate/Master Appendix E, p. 22, equations (E.1)–(E.13), label `app:ab`.
- The proof is native in this manuscript; external fuzzy-testing sources are methodological ancestors only.

## Step-by-step audit checklist

- [ ] Verify all raw masses in (E.4), the PLM conditional means, exact variance, and envelopes.
- [ ] Confirm both truths satisfy approximation budgets relative to singleton classes and both stochastic complexities are exactly zero.
- [ ] Re-derive the common-reference identity (E.6) and positivity of (E.7).
- [ ] Independently obtain `K_0,K_1` by likelihood coefficients and raw-mass multiplication.
- [ ] Recompute (E.11), the cross-label TV bound, and the expected-loss coefficient from the exact target gap.
- [ ] Explicitly check the corrected factor `1/16384` in (E.12), including the TV/testing factor.
- [ ] Verify the all-n branches and final minimum in (E.13).
- [ ] Confirm no public dictionary or latent label is given to the learner.

## Boundary cases and likely failure points

Check `a=0`, `b=0`, `a^2+b^2=q`, `n=16`, and arbitrary declared `s,t`, including zero. Likely failures are the corrected constant, off-class truths accidentally entering a public class, or an incorrect normalization of `E_ell` versus `C_ell` in the Gram energy.

## Falsifier / exact checks

Run the `ab` exact-identity and raw-law falsifier scripts. Recompute the constant chain symbolically from `Delta`, TV upper bound, and (C.1); do not accept a decimal approximation.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model and public budgets |  |  |  |  |
| Common reference/Gram |  |  |  |  |
| Corrected 1/16384 constant |  |  |  |  |
| Testing and all-n closure |  |  |  |  |

## Auditor questions


