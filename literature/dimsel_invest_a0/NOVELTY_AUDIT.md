# DIMSEL-INVEST-A0 novelty audit

## Verdict

`NO DIRECT COLLISION LOCATED; NOT NOVELTY-CLEARED; NOVELTY CREDIT = 0`.

## Field-level findings

1. **Same equal-weight object is known.**  Bomze Theorem 9 and Tinarrage
   Theorem 3 make it impermissible to sell denominator-grid rounding or
   repeated equal-weight barycenters as a new object.
2. **The remaining normalization difference is substantive.**  Those theorems
   use a standard-coordinate or enclosing-ball norm.  DIMSEL asks for a bound
   relative to `M(p)` simultaneously for every support Gram matrix.  There is
   no uniform conversion on highly unbalanced masses.
3. **Sampling ingredients are known.**  Unbiased count rounding, negative
   correlation, pivotal variance domination, cube balancing and type
   quantization receive no novelty credit.  The target-dependent biased
   Loewner certificate is the residual object.
4. **T1/T2 novelty is moot.**  A0 exactly refutes both at `n=d=4`; a false
   headline cannot be selected because it lacks a collision.
5. **T3 remains only a possible residual.**  Tinarrage already has a sharp
   dimension-sensitive transition in another normalization.  Any future T3
   claim must explain why the variance-normalized boundary is mathematically
   and algorithmically different, and must give matching sides rather than a
   single new cell.
6. **T4's canonical form is insufficient.**  The uniform five-mass separates
   direct CD feasibility from the frozen rooted split.  A future
   characterization would need a new object; the split identity alone is a
   standard law-of-total-variance calculation.

## Forward-coverage limitation

OpenAlex, Semantic Scholar and Crossref APIs all returned HTTP 429.  Search and
author-page inspection found no same-object successor, but one citing
manuscript could not be downloaded from OpenReview (HTTP 403).  These are
explicit unresolved coverage gaps.  They prevent publication-grade novelty
clearance even though no direct collision appeared in the 28-full-text
theorem corpus.

## Prohibited inferences

- Search non-hit does not prove novelty or priority.
- Exact fractions absent from an index do not prove novelty.
- The exact A0 counterexample is not an announcement of a first result.
- No `novel`, `first`, or `open` claim is approved for downstream use.

