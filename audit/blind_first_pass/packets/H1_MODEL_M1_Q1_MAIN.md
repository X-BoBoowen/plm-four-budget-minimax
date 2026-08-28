# H1 — Model, M1/Q1 interface, and main-theorem quantifiers

## Claim under audit

For every fixed `rho=(B_0,v_-,v_+,c_rad)`, the paper defines legal nonempty public pairs `Gamma`, compatible PLM laws, and the Q1 risk `sup_Gamma inf_{delta_Gamma Borel} sup_P E|delta_Gamma-beta(P)|`. It claims: emptiness if `v_->B_0^2`; a two-sided rate `q+AB+M+O+P` for all `n>=1` and all budgets in the strict interior `0<v_-<B_0^2`; and a root-`n` outer minimax law at exact saturation `v_-=B_0^2`.

## Quantifiers, assumptions, and dependencies

- Fix `B_0>=3`, `0<v_-<=v_+`, and `c_rad`; constants may depend on this fixed tuple only.
- For each budget tuple in `[0,1]^4`, the outer supremum ranges only over nonempty represented public pairs.
- The estimator may use data, the pair, fixed regularity constants, and declared budgets, but not `P`, nuisance truths, best approximants, or realized errors.
- Dependencies: bounded PLM, constant conditional treatment-residual variance, countable representation, component upper and lower certificates, and the boundary support argument.

## Locations and sources

- Anonymous Candidate and technical Master: pp. 2–3, equations (2)–(5), Theorem 1; Appendix A, p. 10.
- Labels: `eq:plm`, `eq:approx`, `eq:risk`, `eq:terms`, `thm:main`, `app:model`.
- External context: primary works in `source_material/`; no external theorem is asserted to supply the full result.

## Step-by-step audit checklist

- [ ] Verify every bounded variable and residual is defined where used, with no inconsistent envelope.
- [ ] Verify the localized-complexity condition is meaningful at zero budgets and all radii.
- [ ] Verify countable representations make every announced selector Borel without assuming attainment.
- [ ] Verify the order `sup_Gamma inf_delta sup_P` is preserved in every upper and lower invocation.
- [ ] Verify interior constants are pointwise in `rho`, and no limit to saturation is used.
- [ ] Verify the saturation lower is an outer-supremum witness, not a pairwise claim.
- [ ] Verify all `n>=1`, zero-budget, tie, empty, and singleton-variance cases are covered.

## Boundary cases and likely failure points

Inspect `v_->B_0^2`, `v_-=B_0^2`, `a=s=b=t=0`, `n=1`, nonattained class infima, and an uncoded nonseparable class. The most likely failures are a hidden minimax-order exchange, an unobservable selector input, or an implicit pairwise interpretation of a one-pair lower bound.

## Falsifier / exact checks

Attempt to exhibit two legal public pairs for which a purported common estimator is required, or a legal represented class for which the announced first-within-tolerance rule is nonmeasurable. Check the E/S support implications directly on the two-point support.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Model and envelopes |  |  |  |  |
| M1 measurability |  |  |  |  |
| Q1 minimax order |  |  |  |  |
| Main theorem quantifiers |  |  |  |  |

## Auditor questions


