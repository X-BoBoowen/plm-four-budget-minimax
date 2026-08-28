# TTA-ENTROPY-N0 Theorem-Lineage Matrix

| work | learner information | shift | conclusion | mechanism | relation to N0--N3 |
|---|---|---|---|---|---|
| Ben-David et al. 2010 | full source labels + target `X` | includes covariate-shift no-free-lunch settings | DA/reweighting can fail; opposite benefit/harm tasks | indistinguishable worlds | general equivalent ancestor |
| Garg et al. 2022 | full source joint + target marginal; ATC uses confidence/entropy | unspecified families; positive under identified shifts | target accuracy identifiable iff target conditional identified | two compatible conditionals | **equivalent central collision** after coarsening to `Q` and applying the same conditional-risk logic |
| Gulrajani--Hashimoto 2022 | source/target distributions + map class | domain-map ambiguity | sufficient conditions/certificates for identifiability | symmetry/spurious maps | N3-adjacent, different object |
| Schirmer et al. 2025 | calibration labels + target inputs + proxy | evolving TTA | monitored-risk bound under proxy/loss association | separability/transfer condition | already states the missing association |
| Klivans et al. 2024 | source labels + target features | testable distribution shift | efficient accept/learn guarantees and lower bounds | localized moments/disagreement | richer positive N3 lineage |
| Park et al. 2020; You et al. 2019 | source labels + target features | covariate shift/UDA | calibration or target-risk estimates | density ratios/importance weighting | breaks N0 pair under richer access |
| Amoukou et al. 2024 | learned error proxy + target stream | several shifts | harmful-shift detection | sequential proxy testing | action-versus-shift message occupied |
| Deng et al. 2023 | target prediction matrix | empirical shifts | unsupervised accuracy estimator | confidence + dispersity | practical N2 interface; no universal theorem |
| Zhao et al. 2023; Press et al. 2023; Park et al. 2025 | target inputs/model outputs | TTA benchmarks/objectives | harmful adaptation, collapse, entropy limitations | empirical/objective analyses | N0 and broad motivation occupied |
| Bar et al. 2024 | source/target entropy distributions | entropy-matching TTA | online entropy objective control | transport/betting | update ancestor; no no-harm theorem |
| Chandrasekaran et al. 2024 | source labels + target features | distribution shift | discrepancy-based certification | localized discrepancy | richer positive separator |

## Field-level comparison of the closest pair

| field | TTA-ENTROPY-N0 N2 | Garg et al. 2022 | Ben-David et al. 2010 |
|---|---|---|---|
| source information | only `Law_S(Q)` and `E[Y|Q]` | full source joint for identifiability; source validation scores for ATC | full labeled source sample |
| target information | full `Law_T(Q)` | full target marginal / target scores | unlabeled target sample |
| shift | pure covariate shift in hidden `X`; after coarsening to `Q`, conditional correctness can shift | general unknown shift; covariate shift positive when full source/target information identifies conditional | general DA and covariate-shift impossibility settings |
| action | one fixed entropy-quantile step | fixed-classifier accuracy estimation | arbitrary DA or reweighting examples |
| loss | cross-entropy derivative | zero-one accuracy | zero-one error |
| proof | exact eight-atom swap + zero-TV decision lemma | same-information/two-target-conditional identifiability | indistinguishable-task/no-free-lunch constructions |
| residual | explicit full-prediction-marginal derivative illustration | does not print this derivative table | does not print this entropy interface |

The residual is an illustration/specialization, not a new theorem-level
mechanism.  Under the frozen collision rule, Garg's identifiability theorem
plus the standard fixed pre/post loss-contrast specialization, reinforced by
Ben-David's opposite-action no-free-lunch lineage, is an **equivalent
prior-work collision**.  Schirmer et al. separately occupy the field-level
message that a safety monitor needs stable proxy--loss association.

## Controlling collision verdict

`DIRECT WORDING COLLISION: NO.`  
`EQUIVALENT THEOREM/BRIDGE COLLISION: YES.`

No novelty credit is assigned, and search non-hit played no role.

