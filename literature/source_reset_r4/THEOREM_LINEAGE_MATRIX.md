# SOURCE-RESET-R4 Theorem-Lineage Matrix

This matrix records discovery-stage closest-theorem comparisons. Because no Card survived G0--G7, no Card legally entered targeted G8 and the collision reserve remained 0/6. `Not adjudicated at G8` is not a noncollision or novelty claim.

| Field | R4-C01 | R4-C02 | R4-C03 |
|---|---|---|---|
| Setting | separated Gaussian-mixture OU diffusion | FT06 patch-level pMoE joint SGD | binary unlabeled TTA under covariate shift |
| Algorithm | discretized reverse SDE | native joint router/expert mini-batch SGD | FT15 entropy monitor plus entropy-matching update |
| Access | approximate time-indexed score, no component labels | labeled source samples and gradients | labeled source; unlabeled source holdout/target stream |
| Quantifiers | all components and all times over a long horizon | all admissible source distributions; high probability over full trajectory | uniform over calibrated source/target laws |
| Object | moving local score-error/flux cells | discriminative routing cone | entropy statistic versus target-risk derivative |
| Metric/conclusion | relative component mass | eventual proper routing and source generalization | signed cross-entropy-risk change/no harm |
| Closest theorem | FT03 Theorem 2; FT04 Theorems 3.5/3.8; FT05 Lemma 1/Theorem 2 | FT06 Assumption 4.4/Theorem 4.5; FT07 balance band; FT08 mirror descent | FT15 martingale/regret; FT14 localized-discrepancy TDS |
| Closest proof mechanism | global change of measure; density-region control; conditional covariance reduction | router geometry conditional on proper routing; primal--dual load dynamics | betting martingales; localized discrepancy testing |
| Exact residual | relative rare-mode mass from local rather than global error | derive the explicit source assumption from native joint dynamics | determine sign of adaptation risk from entropy signal |
| Discovery-stage collision risk | high: event-TV division is trivial and FT05 is structurally adjacent | medium: direct source gap, but later specialization dynamics may cover variants | high: FT14 shows richer statistic; frozen statement is analytically false |
| G8 status | not reached (G2 kill) | not reached (G5 kill) | not reached (G2 kill) |

No search miss is interpreted as evidence of theorem-lineage distance.
