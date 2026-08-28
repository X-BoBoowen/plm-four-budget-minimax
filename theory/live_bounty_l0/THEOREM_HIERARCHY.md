# Theorem hierarchy

## Status layer

1. **LB1 status lemma:** the explicit one-dimensional source questions are
   theorem-level resolved; no exact high-dimensional residual is source-defined.
   Disposition: ineligible, no mathematics.
2. **LB2 status lemma:** the finite-class approximate-DP quantitative questions
   remain open as stated by the 2026 primary source. Disposition: bounded probe.

## LB2 bounded-probe layer

1. **Lemma P1 — cardinality (`EXACT PROOF`).**
   `|C_{k,N}|=(N+1)^k`.
2. **Lemma P2 — VC lower bound (`EXACT PROOF`).** One selected coordinate from
   each block is shattered, hence `VC>=k`.
3. **Lemma P3 — VC upper bound (`EXACT PROOF`).** Two ordered points in one block
   cannot realize the trace `(1,0)`, hence a shattered set contains at most one
   point per block and `VC<=k`.
4. **Lemma P4 — privacy composition (`EXACT PROOF`).** Blockwise learners are
   parallel private under insertion/deletion; two such changes simulate one
   substitution.
5. **Lemma P5 — heavy-block accuracy (`EXACT PROOF`).** Chernoff control supplies
   enough conditional samples on every block of mass at least `alpha/(2k)`;
   light blocks contribute at most `alpha/2` total error.
6. **Theorem P — product-threshold knockout.** Combine P1–P5 and the current
   private threshold learner.
7. **Consequence — no cardinality amplification.** A double-exponential domain
   makes `log|C|` exponential in `k` while the private upper remains polynomial/
   iterated-logarithmic in `k`.

## Missing hierarchy for a positive LB2 answer

A source-positive kernel would still require both:

1. a different explicit finite class family not decomposable into easy private
   components; and
2. a genuinely approximate-private packing/fingerprinting/representation lower
   bound exceeding `VC+log*Ldim`.

These are independent central obligations. Therefore the single-breakthrough
selection gate fails, and no deep theorem kernel is authorized.

