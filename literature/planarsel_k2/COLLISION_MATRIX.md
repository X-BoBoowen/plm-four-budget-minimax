# PLANARSEL-K2 theorem-level collision matrix

| Field | K2 rare/core theorem | Tripet--Tillé 2026 | Babu--Kumar--Vatedka 2025 | Doerr et al. 2006 | Reznik 2011 |
|---|---|---|---|---|---|
| probability/count object | law over three-category denominator-`n` counts | binary sample indicators with balancing inequalities | generalized probability types / `L1` vectors | binary rounded table | deterministic type lattice |
| bias allowed | required in rare regime and used in n4 core | no; inclusion probabilities exact | main law no; separate deterministic biased map | no; entrywise exact expectation | yes, as shifted deterministic quantizer |
| fixed sum | exactly `n` | fixed sample-size constraint | type denominator `m` | rounded totals, table-dependent | type denominator `n` |
| repetition | categorical counts permit repetition | ground-set sampling without replacement | type counts | binary table cells | type counts |
| full Loewner bound | yes | no | no | no | no |
| normalization | `M(p)` | auxiliary-total residual/variance estimator | scalar Euclidean norm/rate | interval discrepancy | `L_p`/KL covering radius |
| sharp factor | `1/(2n-1)` | none comparable | order/rate bounds | errors below 1 or 2 | high-rate constants |
| arbitrary real `p` | rare theorem all `n`; n4 core all real | arbitrary inclusion vectors under feasibility | arbitrary vector/probability | arbitrary real table | arbitrary simplex input |
| direct rare-face implication | exact constructive theorem | no; unbiasedness conflicts below threshold | no; unbiased sampler conflicts below threshold | no | no law |
| direct n4 atlas implication | exact four-count equality law | no matrix identity | no `M(p)`-relative matrix identity | no | no randomized moment |

## Direct-collision tests

1. **Standard reduction test:** none of the displayed source theorems yields CD
   by substituting the three categories.  Scalar MSE, coordinate quotas and
   interval discrepancy do not imply a `2x2` Loewner inequality.
2. **Unbiased-rounding test:** K1's exact rare-coordinate obstruction rules out
   treating an unbiased theorem as a universal sharp K2 solution.
3. **Biased-type test:** Reznik's bias changes the reconstruction grid and is
   deterministic; K2 keeps legal empirical counts and randomizes among them.
4. **Current-work test:** Tripet--Tillé is the most dangerous forward source,
   but its theorem target is feasibility of balancing inequalities, not
   covariance-optimal target-centered rounding.

## Verdict

`NO DIRECT THEOREM COLLISION LOCATED — ZERO NOVELTY CREDIT`.

The exact n4 identity and rare-face mechanism are not classified as known
corollaries.  A dedicated novelty audit would still be required before any
paper claim; keyword non-hits and field differences alone do not establish
novelty.
