# TTA-ENTROPY-N0 Construction Proof Audit

**Scope:** line-by-line verification of the completed eight-atom population
certificate. This is not a full paper proof and creates no credit.

## Required checks

| Obligation | Certificate | Verdict |
|---|---|---|
| Eight observable atoms | four exact prediction groups times two subtype IDs | PASS |
| Required probabilities | `4/5,1/5,3/5,2/5` from logits `+/-log4,+/-log(3/2)` | PASS |
| Source masses | eight times `1/8` | PASS |
| Target masses | `3,1,3,1,9,3,9,3` over 32 | PASS |
| Valid probabilities | all masses positive; all label conditionals in `[0,1]`; sums explicit | PASS |
| Pure covariate shift | within each world the same atomwise conditional is used at source and target | PASS |
| Source calibration | four exact two-entry averages equal their prediction | PASS |
| Entropy marginal | source `(1/2,1/2)`, target `(1/4,3/4)` on `(H_L,H_H)` in both worlds | PASS |
| Prediction marginal | exact four-point target law identical in both worlds | PASS |
| Common update | frozen quantile objective depends only on common laws; exact direction `v>0` | PASS |
| Loss derivative | atom identity `(q-r)z`; group and total algebra displayed | PASS |
| Opposite nonzero signs | exact `+/-[a/40+3b/20]`, multiplied by common `v>0` | PASS |
| Infinite-data boundary | population summaries exactly equal | PASS |
| Finite-summary law | collapsed source `(Q,Y)` and target `Q` laws exactly equal | PASS |
| No computation masquerading as proof | rational/logarithmic algebra only; no executed program | PASS |

## Observation-interface attack

The complete source labeled distributions differ. Any algorithm that observes
atom-indexed source data can learn different subtype conditionals in the two
worlds; if it also observes target atom identities, it can evaluate the target
reweighting under covariate shift. Therefore the construction does **not**
establish impossibility for the original broad access statement “labeled source
sample plus target covariates.” It establishes indistinguishability only after
the source information is coarsened to the prediction/calibration summary.

Target covariate identities alone have the same unlabeled law in the two
worlds, but become decisive when associated with retained source labels.
Localized, atom- or group-conditioned source correctness information also
breaks the particular pair. This is a scope defect for a universal TTA claim,
not an algebra defect in the frozen certificate claim.

## Loss attack

The historical Card used the phrase “classification risk,” while its derivative
calculation was logistic cross-entropy. Positive scalar temperature changes do
not change hard predictions, so this construction yields no opposite zero-one
risk derivative. The legally audited N0--N2 claims are consequently restricted
to cross-entropy. Quietly relabeling the result as a zero-one safety theorem
would invalidate it.

## Update attack

The common direction is exact for the frozen squared entropy-quantile surrogate.
It is not a theorem about arbitrary entropy matching, entropy minimization, or
TTA. The finite pair therefore supports a fixed-update certificate lower bound,
subject to the naturalness and paper-floor audits; it cannot support a general
adaptation lower bound.

## Construction verdict

`VALID FOR THE FROZEN CROSS-ENTROPY / COARSENED-SUMMARY INTERFACE`.

The terminal `KILL — EIGHT-ATOM CONSTRUCTION INVALID` is not triggered. This
verdict says nothing about novelty, nontriviality, or ICLR eligibility.

