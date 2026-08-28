# H3 — O upper branch, with cold-start checks of (B.18) and (B.20)

## Claim under audit

On the public O-safe cell `x=a+s<=y=b+t` and `bar s<=eta`, the Borel edited-weight estimator satisfies the tail envelope (B.18) and, after deterministic absorption and layer-cake integration, `sup_P E|beta_hat_O-beta(P)| <= C_O{q+ay+x^2}` in (B.20).

## Quantifiers, assumptions, and dependencies

The claim is uniform over every fixed legal public pair, compatible law, `n`, and budgets on the safe cell. It depends on (B.1)–(B.9), countable optimization, the exact hyperplane normalization, calibration (B.10)–(B.16), and correct conditioning under `F_X` and `F_T`.

## Locations and sources

- Candidate/Master Appendix B, pp. 12–14, equations (B.10)–(B.20), labels `app:upper-o-calibration` and `app:upper-o-oracle`.
- External leaf used upstream: H2 only.

## Step-by-step audit checklist

- [ ] Derive the dense Borel chart (B.11), including `T_{1:n}=0` fallback and its probability.
- [ ] Re-derive the comparator bound (B.12) and denominator perturbation (B.13).
- [ ] Verify objective comparison gives (B.14)–(B.16) with the displayed tolerances.
- [ ] Starting from raw observations, independently derive the five-term identity (B.17).
- [ ] Under the stated sigma-fields, bound all five terms without using a D1-random index before a uniform event.
- [ ] Reconstruct every base and `w_z` term of (B.18); identify any omitted covariance or denominator term.
- [ ] Reprove every absorption in (B.19), especially the `h_n<=y` / `y<h_n` split and `ad/(r sqrt n)`.
- [ ] Execute layer-cake integration, including `z<1`, `z>c_2n`, clipping, and `c_2n<1`, to obtain (B.20).

## Boundary cases and likely failure points

Check an active/inactive denominator floor, `a=0`, `s=0`, `x=y`, `n=1`, and nonattained empirical infima. Likely failures are conditioning after fitted substitution, division by a vanishing `r`, double-counting the denominator perturbation, or assuming the safe cell outside its definition.

## Falsifier / exact checks

Construct a finite two-function class and enumerate samples to test exact normalization, the calibration inequality, and the raw identity (B.17). Try a cell with `y<h_n` and maximal legal `a` to challenge the cold-start absorption.

## Verdict table

| Item | PASS | FAIL | NEEDS CLARIFICATION | Locator / comment |
|---|---|---|---|---|
| Borel edit and normalization |  |  |  |  |
| Calibration |  |  |  |  |
| Tail inequality (B.18) |  |  |  |  |
| Expectation (B.20) |  |  |  |  |

## Auditor questions


