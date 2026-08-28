# H4 — R upper branch, with cold-start checks of (B.29) and (B.30)

## Claim under audit

On the public R-safe cell `y=b+t<x=a+s` and `bar t<=eta`, the two-sample calibrated estimator satisfies tail bound (B.29) and expected bound `sup_P E|beta_hat_R-beta(P)| <= C_R{q+bx+y^2}` in (B.30).

## Quantifiers, assumptions, and dependencies

Uniformly over every fixed legal public pair and compatible law on the safe cell. Dependencies are initial fits (B.6)–(B.9), the two-sample uniform process event (B.21), calibration (B.22)–(B.25), denominator identity (B.26), floor (B.27), and raw signed identity (B.28).

## Locations and sources

- Candidate/Master Appendix B, pp. 14–16, equations (B.21)–(B.30), labels `app:upper-r-calibration` and `app:upper-r-oracle`.
- External leaf used upstream: H2 only.

## Step-by-step audit checklist

- [ ] Verify D2 outcomes and D1 covariates enter `H_pi` without conditioning away D1 treatments.
- [ ] Re-derive the uniform bound (B.21) before substituting fitted functions.
- [ ] Verify objective comparison and the `delta_z/sqrt(lambda_R)` term in (B.24).
- [ ] Derive (B.25) for every represented `f`, then justify substitution `f=hat pi-g_pi`.
- [ ] Recompute (B.26) and all terms controlling the denominator floor.
- [ ] Starting from the raw ratio, independently derive signed identity (B.28).
- [ ] Bound each displayed term under its correct sigma-field and reconstruct (B.29), including `d/r` amplification.
- [ ] Reprove `bd`, `bd/(r sqrt n)`, and `d/(nr)` absorption on both cold-start subcases.
- [ ] Perform the full layer-cake and clipping calculation to derive (B.30) for all `n`.

## Boundary cases and likely failure points

Check `t=0`, `b=0`, `y=x` (which should not enter R), active floor, a random D1 fitted index, and `x<h_n`. Likely failures are an invalid conditioning order, a sign error in (B.28), an unbounded denominator ratio, or applying a uniform event only pointwise.

## Falsifier / exact checks

Enumerate a finite covariate/treatment model, compute both sides of (B.28), and perturb `hat pi` to challenge the denominator floor. Stress-test the `x<h_n` absorption with legal extreme budgets.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Two-sample calibration |  |  |  |  |
| Denominator control |  |  |  |  |
| Tail inequality (B.29) |  |  |  |  |
| Expectation (B.30) |  |  |  |  |

## Auditor questions


