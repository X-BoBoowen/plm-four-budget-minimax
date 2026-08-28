# Round 2 Closest-Work Comparisons

## R2-G01 — MoE proxy-to-intervention boundary

| Work | Input/intervention | Result actually supplied | Delta still required | Collision status |
|---|---|---|---|---|
| Fedus et al. 2022 | top-1 routing + balancing | operational sparse MoE baseline | causal proxy validity | framework neighbor |
| Qiu et al. 2025 | balance-loss implementation scope | local scope can suppress specialization | matched ablation-validity boundary | strong neighbor |
| Guo et al. 2025 | post-training specialization losses | improves specialization/performance | observational-to-causal calibration | metric/method neighbor |
| Wang et al. 2026 | routing and hidden geometry | routes can reflect geometry, not domain expertise | redundancy/balance phase boundary | strong preprint neighbor |
| Engmann et al. 2026 | three high-redundancy MoEs; ablation | population proxies fail to predict causal importance | low-redundancy positive regime and theory | closest negative result |
| Yoon et al. 2026 | equal-compute counterfactual routes | hard-token routing blind spot | expert-level proxy boundary | closest adjacent object |

**Field-level novelty condition:** “another specialization metric” is closed.
Only a matched, explained transition between invalid and valid causal-proxy
regimes is distinct enough to audit further.

## R2-G02 — minimal history for deletion

| Work | Information available | Result | Delta required | Collision status |
|---|---|---|---|---|
| Bourtoule et al. 2021 | shards/slices/checkpoints | efficient partial retraining | minimality and strict trace hierarchy | systems baseline |
| Chourasia & Shah 2023 | declared randomized deletion process | deletion-privacy critique/guarantees | multistage history statistic | conceptual neighbor |
| Gupta et al. 2024 | sequential edits | gradual/catastrophic forgetting | retrain-consistent deletion information | phenomenon only |
| Block et al. 2025 | final model + gradients/retained objective | gradient-update limitation and replacement target | history hierarchy | strong negative neighbor |
| Yu et al. 2025 | final/path-oblivious local access | multistage path-dependence impossibility | separate named trace classes | closest theorem |
| history/influence methods | checkpoints, gradients or Hessians | approximate removal/rollback | coarsest sufficient statistic, lower bounds | likely collision family |

**Field-level novelty condition:** a final-model-only impossibility is closed.
The next audit must show a strict intermediate hierarchy that is neither Yu et
al.'s example nor checkpoint rollback under a new name.

## R2-G03 — curriculum–LR mechanism

| Work | Mathematical object | Result | Delta required | Collision status |
|---|---|---|---|---|
| Weinshall & Amir 2020 | convex difficulty ordering | convergence depends on ideal difficulty/current loss | LR-decay/curvature interaction | classical neighbor |
| Haochen & Sra 2019 | random shuffling, smooth finite sum | nonasymptotic convergence advantage | quality order and matched exposure | optimization neighbor |
| Safran & Shamir 2020 | quadratic shuffling lower bounds | single/repeated-shuffle gaps | LR curriculum mechanism | lower-bound neighbor |
| Cha et al. 2023 | shuffling-SGD lower bounds | tighter condition-number dependence | data-quality schedule link | lower-bound neighbor |
| Lok et al. 2025 | least-squares minibatches | noncommutative polynomial controls dynamics | commuting/noncommuting curriculum boundary | closest mathematical neighbor |
| Liu 2026 | smooth-convex random reshuffling | RR dominates SGD over broad stepsizes | deterministic quality order + LR assignment | strong framework neighbor |
| Luo et al. 2026 | identity-Hessian 2D points and LLM pretraining | LR decay downweights late high-quality data; moderate decay/SWA help | heterogeneous/noncommuting curvature boundary | closest ML phenomenon/result |

**Field-level novelty condition:** a matrix-product expansion is not enough.
The audit must show that the proposed invariant changes the interpretation or
design conclusion of Luo et al., and is not a corollary of shuffling-SGD theory.

## Required next comparison granularity

For each admitted record, the next phase must compare definitions, quantifiers,
observation model, finite objects, assumptions, conclusion and counterexample
scope theorem by theorem.  Citation adjacency or absence of an identical title
is not enough.

## Phase 1R2.5 terminal update

The required field-level audit is complete; the earlier admission language above
is historical and is superseded as follows.

| Gap | Closest result/framework after full audit | Exact residual | Terminal effect |
|---|---|---|---|
| `R2-G01` | Salomone et al. causal modularity protocol; Engmann/Yoon proxy-to-ablation regimes; generic intervention nonidentifiability | an ex ante observable router/function condition predicting coalition-aware response | residual has no stable low-compute theory identity; `DEMOTE-NOT-THEORY` |
| `R2-G02` | Cherapanamjeri et al. central/ticketed space bounds; Ghazi et al. mergeable ticket schemes; Ullah et al. stochastic replay | a specified path-dependent learner and bit/deletion-time model | unrestricted minimum is the counterfactual quotient; concrete branches are occupied; `CLOSED/KILL` |
| `R2-G03` | Lok et al. exact noncommutative dynamics; Liu and classical reshuffling results; BCH/ordered products | an ex ante quality statistic controlling finite-time risk sign beyond the full product | exact residual is standard affine ordered-product algebra; `CLOSED/KILL` |

The ten-field comparison tables and decisive full-text loci are in
`literature/round2/collision/R2_G01_MOE.md`, `R2_G02_UNLEARNING.md` and
`R2_G03_CURRICULUM.md`.
