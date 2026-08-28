# Assumption Delta Audit

## Before and after

| Field | Candidate-C2 literal field | R1 corrected field | Delta classification |
|---|---|---|---|
| law variables/truths | bounded by `B0` | unchanged | none |
| target | `beta_0 in [-3,3]` | unchanged | none |
| treatment residual variance | constant in `[v_-,v_+]` | unchanged | none |
| public candidates | called “bounded,” no fixed uniform bound in authoritative tuple | pointwise bounded by fixed `B_G>0` | explicit narrowing/completion |
| represented candidates | pointwise-dense, no explicit common envelope | representation lies in same `B_G` envelope | explicit narrowing/completion |
| regularity tuple | `(B0,v_-,v_+,c_rad)` | `(B0,B_G,v_-,v_+,c_rad)` | one fixed coordinate added |
| localized complexity | positive-radius condition | unchanged | none |
| learner information | pair, representation, exact budgets, fixed tuple | same, now including `B_G` | disclosure of fixed input |
| estimator | pair-specific Borel | unchanged | none |
| runtime/adaptation | unclaimed | unchanged | none |

## No hidden implication

The correction does not assert that localized Rademacher control implies a pointwise bound. It imposes the pointwise bound directly. It does not use clipping, star-shapedness, class scaling, global complexity, an optimization oracle, or an unknown-budget procedure.

## M1 and Q1 effect

The new envelope is declared before the public pair is admitted. Hence every `Gamma` in the outer supremum shares the same fixed envelope coordinate. A pair may still depend on `n` and declared budgets exactly as before, but its envelope cannot. The rule may use `B_G` because it is part of `rho`; it still cannot use the law, truths, best approximants, realized errors, or hard labels.

## Lower theorem effect

The rescaled `lambda_rho` remains positive for every fixed `B_G>0`. All five component lower bounds persist. The constants now may degenerate as `B_G` tends to zero, just as existing constants may degenerate as `c_rad` tends to zero or variance slack closes. No uniform boundary claim is made.

## Positioning effect

Every abstract/setup/limitation comparison must say “bounded represented public classes with a fixed declared class envelope.” This is more restrictive than unbounded black-box learners and is part of the practical-significance limitation. It is not presented as an algorithmic contribution.

## Unauthorized assumptions checked absent

- unknown-budget adaptation: absent;
- heteroskedastic extension: absent;
- common estimator across public pairs: absent;
- polynomial-time or finite-oracle access: absent;
- causal target: absent;
- star-shaped or scaling closure: absent;
- global Rademacher bound replacing the local condition: absent.

