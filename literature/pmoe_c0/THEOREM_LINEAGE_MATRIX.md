# PMOE-C0 Theorem-Lineage Matrix

| Work | Native input/access | Router/expert training | Routing object | Main result | Implies source 4.4? | Collision |
|---|---|---|---|---|---:|---|
| Chowdhury et al. 2023 | finite labeled patch samples; joint minibatch SGD | simultaneous | top-`l` patches per expert | conditional sample-efficiency theorem | assumes | source |
| Chen et al. 2022 | finite cluster-patch samples; noisy top-1 | joint router GD + normalized expert GD | input-to-expert cluster routing | correct specialization and generalization | no | closest earlier dynamics, different object |
| Dikkala et al. 2023 | Gaussian clusters; sample-seeded or population GD | simplified trainable router/experts | cluster-to-expert | cluster recovery | no | different data/object/access |
| Kawata et al. 2025 | fresh-sample nonlinear regression | four separated phases | cluster-to-professional expert | polynomial sample/runtime recovery | no | staged, not joint |
| Liao--Kyrillidis 2025 | Gaussian population MSE | joint gradient flow | soft router--expert parameter pairs | sequential feature recovery | no | smooth population model |
| Ahrac et al. 2026 | language-model tokens and large-scale training | joint in analysis/experiments | router--expert geometry | gradient coupling and empirical mechanism | no | no matching theorem |
| Li et al. 2025 | class-structured transformer data | staged experts; continuous router | class-to-transformer | specialization plus fast convergence | no | different architecture/algorithm |
| Wang et al. 2026 | robot images; frozen expert library | router-only downstream | patch-to-frozen expert | gradient identity and empirical collapse mitigation | no | hostile mechanism, no matching theorem |

## Field-level comparison

- **Input:** none matches the one-discriminative-patch plus continuous
  irrelevant-pattern-ball distribution.
- **Access:** the closest joint theorems use noisy top-1 expert routing,
  population flow, normalized expert updates, or staged training.
- **Quantifiers:** none proves an all-population-input, all-later-times weak
  max-gate property for source Algorithm 2.
- **Conclusion:** existing results establish other specialization/recovery
  notions; they do not imply Assumption 4.4 by a standard reduction.
- **Novelty caution:** absence of direct equivalence in this bounded corpus is
  field-level noncollision evidence only, not novelty or priority credit.

## Collision verdict

`NO DIRECT OR EQUIVALENT THEOREM COLLISION FOUND IN THE FROZEN PRIMARY CORPUS — NO NOVELTY CREDIT`

