# H2 — Bartlett–Bousquet–Mendelson Theorem 2.1 transfer

## Claim under audit

For a countable centered class `W` with `|W(w)|<=B` and `E W(w)^2<=sigma^2`, define `R=E_{data,epsilon} sup_w |n^{-1} sum_i epsilon_i W_i(w)|` and `Z=sup_w |P_n W(w)|`. The manuscript claims

`P{ Z > 4R + sqrt(2 sigma^2 z/n) + 8Bz/(3n) } <= 2 exp(-z)`

for the stated range of `z`, by transfer from Bartlett–Bousquet–Mendelson Theorem 2.1.

## Quantifiers, assumptions, and dependencies

- Every `n>=1`, every `z>0`, one iid sample, a countable class, uniform centering/range/variance.
- No clipping, conditioning, fixed-point equation, critical-radius assumption, or hidden lemma may enter unless explicitly justified.
- Dependency: only the cited source theorem plus enlargement of the class by negatives.

## Locations and sources

- Candidate/Master Appendix B, p. 11, Lemma 4, equation (B.2), label `lem:supremum-bernstein`.
- Source: `source_material/bartlett_bousquet_mendelson_author_version.pdf`, Theorem 2.1 (author-version PDF pp. 6–7; journal pp. 1503–1504). See the separate field dossier after first pass only after submitting an independent issue list.

## Step-by-step audit checklist

- [ ] Transcribe source `[a,b]`, variance `r`, confidence `x`, tuning `alpha`, Rademacher definition, probability, and measurability conditions.
- [ ] Set `[a,b]=[-B,B]`, `r=sigma^2`, `x=z`, and `alpha=1`; recompute every coefficient.
- [ ] Enlarge by negatives and prove the source one-sided supremum equals the paper's absolute supremum.
- [ ] Compare the source expectation with the paper's `R`, including normalization and outer expectations.
- [ ] Recompute `(b-a)(1/3+1/alpha)z/n` and the Rademacher coefficient.
- [ ] Check that countability supplies the source measurability requirement.
- [ ] Decide whether changing failure probability from `exp(-z)` to `2exp(-z)` is conservative.
- [ ] Check whether any fixed-point, clipping, conditioning, or separability assumption has been silently introduced.

## Boundary cases and likely failure points

Check `B=0`, `sigma=0`, a singleton class, `z` small/large, and a class not closed under negation before enlargement. Likely failures are a factor-of-two range error, confusion between expected and empirical Rademacher terms, or a one-sided/two-sided mismatch.

## Falsifier / exact checks

For a singleton centered Rademacher variable and for the symmetric two-function class, calculate both sides exactly or numerically at small `n`. Such checks may falsify constants but cannot establish the theorem transfer.

## Verdict table

| Source field | PASS | FAIL | NEEDS CLARIFICATION | Auditor comment |
|---|---|---|---|---|
| Function range and variance |  |  |  |  |
| Rademacher term |  |  |  |  |
| One-/two-sided supremum |  |  |  |  |
| Constants and probability |  |  |  |  |
| Measurability and hidden conditions |  |  |  |  |

## Auditor questions


