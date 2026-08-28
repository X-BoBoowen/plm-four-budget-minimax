# RBF-C0 Theorem-Lineage Matrix

## Matrix A — native setting and algorithm fields

| Work | MDP type | Exact algorithm | Access | Learning rate | Exploration | Material assumptions | Burn-in |
|---|---|---|---|---|---|---|---|
| Robertson et al. 2025 | Finite-horizon, undiscounted, tabular | Unmodified stagewise softmax REINFORCE; one trajectory; no baseline/regularizer | Online trajectories | Any fixed constant `eta>0` | Implicit/endogenous | Bounded rewards; reachable state-actions; positive gaps only where ordering is used; ties allowed | Random/implicit “large enough” stagewise times |
| Klein et al. 2024 | Finite-horizon, undiscounted | Simultaneous PG and backward dynamic PG; exact or sampled batches; no regularizer | Exact gradient or sampled batches | Explicitly small; sampled theorem scales step with run length | Softmax plus controlled coupling | Distribution/initialization constants; batch and horizon conditions | Deterministic design horizon plus stopping time controlling deviation |
| Labbi et al. 2026 | Discounted infinite horizon | `f`-softargmax, coupled `f`-divergence regularization, projection, truncated batched rollouts | Batched trajectories | Explicit small constant bounded by smoothness | Regularization/projection | Parameterization-dependent smoothness; regularized target | No Robertson-type burn-in; bias/truncation terms |
| Mei et al. 2020 | Discounted infinite horizon | Exact softmax PG; entropy variant also studied | Exact gradient/model-level expectation | Specified small constant | Softmax; entropy only in variant | Full-support initial distribution; trajectory minimum optimal-action probability | None/random quantity only in constants |
| Li et al. 2021 | Discounted infinite horizon | Exact softmax PG on constructed three-action MDP | Exact gradient | Small constant `eta` | Benign initialization, exact dynamics | Hard state chain; controlled mismatch | Deterministic lower-bound transient |
| Lu et al. 2024 | Bandit and discounted tabular MDP | Exact Armijo line search; stochastic parallel-IS Update 2 | Exact gradient or parallel on-policy samples | Adaptive exact / exponentially decreasing stochastic | Implicit plus designed schedule | Strong-growth and estimator conditions | Deterministic schedule-dependent transient |
| Mei et al., Small Steps | Stochastic bandit | Same single-sample softmax gradient-bandit update | Online arm/reward samples | Any fixed constant | Implicit/endogenous | Bounded rewards; unique best arm in theorem statement | Random/implicit sufficiently large `tau` |
| Mei et al., Stochastic Gradient Succeeds | Stochastic bandit | Same single-sample update | Online arm/reward samples | Problem-specific small constant for quantitative theorem | Implicit/endogenous | No reward ties for principal proof; random minimum optimal probability in rate | Implicit through random constant `c` |
| Zhang et al. | Discounted infinite horizon | Softmax REINFORCE with log barrier, phases/doubling, rollout truncation, optional mini-batch | One/fixed mini-batch trajectories | Decaying, phase-dependent | Explicit log-barrier regularization | Full-support start; bounded baseline; truncation and regularization schedules | Deterministic phases; martingale control of bad episodes |

## Matrix B — conclusion, probability, rate, and audit relation

| Work | Probability | Conclusion metric | Parameter-explicit rate | Theorem locator | Relation to Residual A | Relation to Residual B |
|---|---|---|---|---|---|---|
| Robertson et al. 2025 | a.s.; Appendix-E eventual pathwise rate | Value convergence; post-`tau` average gap | No explicit quantile for `tau`; Appendix E leaves constants/times implicit | Lemma 4.1; Thm. 4.2; Lemma 5.1; Thm. 5.2; Thms. E.1--E.3 | Source endpoint; leaves A open | Does not supply or validate `B_R3` |
| Klein et al. 2024 | High probability for sampled method | Finite-time final-policy/value control | Yes under small steps and large batch | Thms. 3.5, 4.1; Lemma D.9 | Adjacent; algorithm/step/batch quantifiers differ | Does not address |
| Labbi et al. 2026 | Expectation | Regularized last iterate | Yes, with parameterization-dependent constants and bias | Thm. 4.3; Cor. 4.4--4.6 | Adjacent/incomparable | Does not address |
| Mei et al. 2020 | Deterministic exact-gradient | Last-iterate value gap | `O(1/t)` with problem/init constants | Thms. 4, 9, 10 | Exact-gradient ancestor | Does not address; rate assumptions differ |
| Li et al. 2021 | Deterministic exact-gradient lower bound | Iterations to fixed value accuracy | Includes `Omega(1/eta)` and severe state/effective-horizon dependence | Thm. 1 | Adjacent lower lineage | Supports small-eta objection; not alone a direct refutation |
| Lu et al. 2024 | Expectation | Bandit/MDP convergence | Explicit for changed schedules/estimators | Thms. 5--6 and corollaries | Adjacent; native learner differs | Does not address |
| Mei et al., Small Steps | a.s. | Policy convergence; post-`tau` average gap | `O(log T/T)` only after implicit `tau`, implicit `c` | Thms. 2--3 | Closest bandit ancestor; leaves quantitative transient | Does not validate `B_R3` |
| Mei et al., Stochastic Gradient Succeeds | a.s. convergence; expected rate | Policy convergence/expected last-iterate gap and regret | `O(1/t)` at a particular small step; constant uses random `c` | Thms. 5.1, 5.5, 5.6 | Quantitative small-step bandit ancestor | Does not address arbitrary-eta frozen law |
| Zhang et al. | Anytime high probability and a.s. average regret | Regret / average gap | Explicit sublinear rate under modified algorithm | Thms. 5--6; Cor. 7 | High-probability ancestor, not equivalent | Does not address |

## Field-level collision result

No row simultaneously matches Robertson's native finite-horizon,
single-trajectory, unregularized algorithm; the `forall eta>0` fixed-rate
quantifier; an explicit high-probability burn-in quantile; and a
parameter-explicit finite-sample average-gap law. The matrix therefore finds
no direct/equivalent collision for Residual A in the frozen corpus. It does
not establish novelty.

Residual B is not saved by this noncollision: the exact frozen formula fails
the separate pathwise small-eta quantifier audit.
