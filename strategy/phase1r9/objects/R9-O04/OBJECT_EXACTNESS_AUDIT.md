# `R9-O04` Object Exactness Audit

1. **Identity/authority.** `R9-O04`, Source `R9-S07`; frozen allocation; card hash deferred to manifest.
2. **Map/type compatibility.** Source learner maps task-indexed batches/buffers to `W`; frozen D04 learner maps an ordered prefix/state to a prediction before label. Input types differ.
3. **Dimension register.** Source `t,T,n,n~` explicit; feature/model dimensions source-general. The fatal issue is order/access, not missing numeric dimension.
4. **Unspecified-dimension check.** No dimension repair can remove visible task IDs or batch revelation.
5. **Observed/unavailable access.** Source observes task boundaries, entire current labeled batch, and per-task buffers; frozen D04 forbids these as anticipatory/task-ID inputs.
6. **Target/metric check.** Aggregate generalization is defined but not the frozen online cumulative/retained predictive target under the same transcript.
7. **Interaction/randomness check.** Certified conflict: labels for the current batch precede optimization, not per-example prediction.
8. **Literal quantifier check.** `sample task batch → learn → evaluate` differs from `observe x_t → predict → observe y_t → update`.
9. **Asymptotic check.** Finite task-batch bounds; no task-free uniformity.
10. **Compute/oracle check.** Information quantities are analytical; no matching one-pass encoded input algorithm is specified.
11. **Local restriction/hidden reduction.** Converting task-batch i.i.d. analysis to an unmarked nonstationary stream is a material new reduction.
12. **Historical/source inheritance.** Source and D04 historical warnings correctly separated.
13. **First failure.** `INTERACTION-ORDER CONFLICT`.
14. **Disposition.** `EXACT-OBJECT FAILURE — CLOSE BEFORE DESCRIPTOR SLATE — INTERACTION-ORDER CONFLICT`.

