# H11 — Max-to-sum assembly, empty/saturation strata, and all-n closure

## Claim under audit

Five component lower bounds on the same outer minimax scalar combine by a maximum, then deterministic algebra gives `R >= c_min,rho (q+X)/10`. Separately, the bounded residual envelope makes the experiment empty above saturation and identifies `pi_0=0` at exact saturation, yielding `3/(128 sqrt n) <= R <= 1/sqrt(2n)`.

## Quantifiers, assumptions, and dependencies

Assembly is for every strict-interior fixed `rho`, `n>=1`, and budget tuple. Hard public pairs may differ because `Gamma` is outermost. Boundary claims use `|u|<=B_0`, conditional centering, and one singleton-pair lower experiment; they do not use interior constants.

## Locations and sources

- Candidate/Master Appendix G, p. 25, equations (G.1)–(G.3); Appendix H, p. 26, equations (H.1)–(H.6); labels `app:assembly`, `app:boundary`.
- Component dependencies: H6–H10.

## Step-by-step audit checklist

- [ ] Place each hard pair separately into the outer supremum and derive the maximum (G.1) without adding Bayes risks.
- [ ] Reprove `S_0<=X<=2S_0` at all zeros and ties.
- [ ] Recompute the factor five (maximum to sum) and factor two (budget equivalence), hence factor ten.
- [ ] Verify every component all-n closure covers equality between branches.
- [ ] Derive emptiness for `v_->B_0^2` without assigning an arbitrary empty-set risk.
- [ ] At equality, derive `u=+/-B_0` conditionally, `pi_0=0`, and the moment identity for `beta_0`.
- [ ] Recompute saturation upper variance and lower Hellinger/TV/testing constants.
- [ ] Confirm the saturation lower is only an outer witness and no interior limit is invoked.

## Boundary cases and likely failure points

Check all budget zeros/ties, `n=1`, each component's branch equality, `v_+=v_-`, and the exact support intersection at saturation. Likely failures are illegitimate addition across pairs, a missing all-n corner, or continuing `m_rho` to zero at saturation.

## Falsifier / exact checks

Enumerate rational budgets to seek violations of (G.2), then prove any candidate exactly. Enumerate the two-point saturation support and the binary response experiment to verify (H.1)–(H.6).

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Max-to-sum assembly |  |  |  |  |
| Deterministic equivalence |  |  |  |  |
| All-n closure |  |  |  |  |
| Empty stratum |  |  |  |  |
| Saturation stratum |  |  |  |  |

## Auditor questions


