# TTA-ENTROPY-N0 Claim-Scope Audit

## Ladder verdict

| level | mathematical support | legal scope | verdict |
|---|---|---|---|
| N0 | World B has a harmful small cross-entropy step | one fixed entropy-quantile update | VALID |
| N1 | entropy-law-equivalent worlds have opposite derivatives | `sigma(O_1)` certificates only | VALID |
| N2 | the complete target prediction law is also identical | `sigma(O_2)` certificates only | **MAXIMAL VALID LEVEL** |
| N3 | no minimal added observable and matching positive theorem are proved | would require a new sufficiency/minimality result | NOT JUSTIFIED |

## Quantifier audit

The legal N2 order is: for every `sigma(O_2)`-measurable certificate `C`,
there exists a world in the fixed two-world class on which `C` cannot return
the correct derivative sign.  It is not: there exists one update on which
every TTA algorithm fails.  It also does not quantify over learned
representations, arbitrary optimizers, or all entropy-matching objectives.

The update is public and common.  The certificate sees population summaries,
so the obstruction is not estimation noise.  Source calibration is exact and
the within-world shift is covariate shift, but those conditions do not make
`O_2` sufficient because `O_2` discards subtype-conditioned source labels.

## Claims that are forbidden by the evidence

- impossibility for TTA in general;
- impossibility with retained atom-indexed source labels and target features;
- an impossibility theorem for zero-one risk;
- a result for arbitrary entropy minimization, online streams, or non-small
  steps;
- minimality of “confidence-stratum correctness association”;
- a sharp sufficient-information/no-harm boundary;
- novelty, priority, or allocation credit.

## Naturalness audit

The interface is coherent for an intentionally compressed post-training
monitor that stores only a calibration table and observes target predictions.
It is not the native information model of all TTA systems: many methods see
target examples/features, and safety or performance monitors can retain
source validation pairs or train an error estimator.  Because full source
labels plus target covariate identities identify the risk in this full-support
covariate-shift table, the negative result is caused by a declared information
coarsening rather than an intrinsic failure of covariate-shift adaptation.

## Scope verdict

`N2 VALID, BUT ONLY FOR THE FROZEN COARSENED-SUMMARY CROSS-ENTROPY CERTIFICATE`.

That is a legal theorem statement; it is not yet a field-level distinct paper
claim.

