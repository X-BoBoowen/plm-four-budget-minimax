> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-UPPER-R2 Adversarial Review — TAME-Proof Emphasis

## Assessment boundary

This is a proof-packet review, not a manuscript or an editorial decision. The
claim under review is that the frozen O/R-only estimator supplies the missing
global four-budget upper theorem.

## Overall assessment

The packet transcribes Algorithm 1 accurately and makes the O/R branch,
sample use, tuning, and normalization visible. It also derives the same
structural decompositions as the source's Theorem-2.1 proof. It does not close
the generic oracle proof for the exact frozen numerical radii.

## Strengths

- A and D are genuinely absent rather than hidden in a fallback.
- O normalization and R denominator truncation are treated separately.
- The R two-sample moment program preserves the needed conditional
  mean-zero treatment residual.
- The approximate-objective tolerance is propagated as `tau/lambda`.
- Theorem 3.1 is used only for Layer S.

## Reject-level concerns

1. The public theorem states `lambda asy (...)^2` but gives no admissible
   interval. R2 freezes one ratio without an independent numerical theorem.
2. The available source proof controls a same-class setting using suppressed
   `poly(c)` constants. R2 has not certified that the fixed number 64 covers
   the separate-class initial-fit and objective-comparison constants.
3. An approximate adversarial minimizer is plausible, but the source theorem
   is written for exact argmins; the extension needs the complete constant
   ledger, not only the `tau/lambda` rate observation.

## Interested readership and significance

Researchers in semiparametric theory and black-box debiasing would care if a
global TAME-only characterization were completed: it would remove two unsafe
or unnecessary estimator branches. At present the proof packet establishes a
conditional reduction, not that conclusion.

## Recommendation posture

`WITHHOLD THEOREM PROMOTION; TERMINAL B IS SUPPORTED`.

