# TTA-ENTROPY-N0 Frozen Claim Ladder

**Freeze time:** `2026-08-11T18:46:57.6502148+08:00`  
**Status:** `FROZEN PRE-SEARCH — ALL CLAIMS CANDIDATE / UNPROVED / NOT NOVELTY-AUDITED`

## N0 — Method-specific failure

There exists a finite, perfectly source-calibrated, pure-covariate-shift,
infinite-data world in which the fixed entropy-quantile-matching update
increases target cross-entropy risk.

## N1 — Entropy-certificate impossibility

For the world class and `O_1` in the frozen interface, no
`sigma(O_1)`-measurable certificate can uniformly determine the sign of the
same fixed update's target cross-entropy directional derivative. Equivalently,
there are `O_1`-equivalent worlds with opposite nonzero signs.

## N2 — Prediction-marginal impossibility

The N1 statement continues to hold for the strictly richer interface `O_2`
that exposes the full target predictive-probability law rather than only its
entropy law. This does not cover full source data, target labels, localized
features, or arbitrary adaptation algorithms.

## N3 — Sharp information boundary

There is an explicitly ordered additional observable or noncircular condition
`A` such that (i) the N1/N2 two-world ambiguity is necessary without `A`, and
(ii) with `A`, a matching, nonvacuous possible/no-harm certificate follows
under the same native loss, shift, and update model. “Use more information” is
not a boundary, and a target-risk sign assumption is circular.

## Selection rules

- N0 alone is below the frozen ICLR floor.
- N1/N2 require the exact sigma-field and cannot be lifted to arbitrary TTA.
- N2 is materially stronger than N1 only if it survives the full prediction
  marginal rather than exploiting `h(q)=h(1-q)`.
- N3 is not inferred from a list of intuitively helpful observables. If its
  positive half needs an independent statistical-learning theorem, it is an
  independent bridge.
- The audit may select only N0, N1, N2, or N3. It may not invent a fifth claim
  after searching.

