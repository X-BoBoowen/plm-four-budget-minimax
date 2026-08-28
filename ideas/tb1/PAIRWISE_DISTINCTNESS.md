# TB-1 Pairwise Distinctness Audit

**Timing:** pre-deduplication was performed before simultaneous object freeze;
this file records that frozen comparison and does not use fatal outcomes to
choose which object exists.

| Pair | Source lineage | Learner/access | Challenged assumption | Central mechanism | Positive/negative certificate | ML consequence | Verdict |
|---|---|---|---|---|---|---|---|
| `S01` vs `S02` | Adam optimization vs PAC ICL | Stochastic gradients and adaptive recursion vs frozen sequence predictor and prompt samples | Critical curvature-growth exponent vs concatenation independence | Adaptive normalization/trajectory escape vs likelihood-ratio accumulation under dependence | Critical Lyapunov or scalar Adam orbit vs dependent posterior concentration or finite-state ambiguity | Optimizer stationarity vs prompt task identification | `DISTINCT` |
| `S01` vs `S03` | Generalized-smoothness Adam vs mean-field exact GN | Stochastic discrete adaptive optimizer vs deterministic continuous exact GN/Jacobian solve | `rho<2` vs nearly optimized linear initialization | Critical gradient self-normalization vs NTK eigenvalue loss/recovery | Critical exponent inequality/orbit vs NTK nonsingularity/blow-up | Broad nonconvex stationarity vs feature-learning network interpolation | `DISTINCT` |
| `S02` vs `S03` | ICL learning theory vs neural optimization | Prompt/pretraining distributions vs model derivatives and exact flow | Dependence vs initialization residual | Posterior likelihood concentration vs kernel singularity dynamics | Markov likelihood dichotomy vs eigenvalue-flow/blow-up dichotomy | ICL sample efficiency vs GN global convergence | `DISTINCT` |

No pair shares a theorem lineage, native input, central bridge, or negative
certificate. The portfolio is not three notational variants of a generic
“weaken an assumption” pattern. No merge or pre-freeze deletion was required.
