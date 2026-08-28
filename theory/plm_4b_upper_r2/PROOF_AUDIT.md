# PLM-4B-UPPER-R2 Proof Audit

## Gate ledger

| Gate | Verdict | Evidence |
|---|---|---|
| authority integrity | pass before execution | controlling hashes matched |
| `V<=W<=4V` | pass | complete analytic proof |
| estimator purity | pass | only O/R/fallback |
| selector | pass | factor-two theorem |
| fallback | pass | explicit O and R partitions |
| initial fits | conditional pass | analytic lemma under source-compatible measurable oracle |
| HCS bridge | pass | all-radii proof, no linear log term |
| O Layer S | pass | field-level Theorem 3.1 substitution |
| R Layer S | pass | independent field-level substitution |
| O Layer I | incomplete | exact frozen constant closure missing |
| R Layer I | incomplete | exact frozen constant closure missing |
| expected risk | conditional pass | independent integration lemma |
| minimax quantifiers | conditional pass | correct witness-before-sup chain |
| R1 regression | pass algebraically | O routing; no D |

## Decisive proof gap

The source uses `poly(c)` throughout the available same-class proof and omits
the generic Theorem 3.1 proof. R2 reconstructed the separate-class O/R
identities, objective comparisons, normalization, calibration, conditional
independence, and rate algebra. It did not complete a line-by-line numerical
constant expansion proving that the frozen `64` error radii and `1/64`
threshold simultaneously satisfy all initial-fit, HCS, weight-comparison, and
denominator events.

This is not evidence that the oracle inequalities are false. It is also not
legal to replace the frozen numbers after observing the gap. Consequently
Layer I is incomplete and Terminal A is unavailable.

## Scope

- The TAME-only rate reduction is valid conditional on Theorem 3.1.
- No exact selector/fallback counterexample was certified.
- No material statistical assumption was proved necessary.
- The global four-budget characterization is not promoted.
- K2 lower laws and the Formal Idea remain unchanged.

## Terminal implication

The registered evidence exactly matches Terminal B.
