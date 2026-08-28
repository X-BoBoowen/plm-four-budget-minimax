# DIRECT-BOUNTY-B1 Residual-Gap Gate Audit

Gate decisions apply to the residual after the resolution verdict. `PASS`
means eligible for the frozen survivor selector, not novel, true, proved, or
authorized for formulation. The first `FAIL` is terminal for selection.

## B1-OP01 — Adversarial-context JDP linear contextual bandits

Residual: determine whether the adversarial-context minimax JDP regret has an
additive `T`-independent privacy price (with source-correct `d,K,epsilon,delta`
dependence), or establish a source-model lower bound forcing the remaining
`T`-dependent privacy correction.

| Fatal gate | Result | Evidence/reason |
|---|---|---|
| 1. Complete original and residual quantifiers | PASS | The official Defs. 1–2 fix the learner, adjacency, regret and adversarial context quantifier; the residual is the unmatched `T`-dependence between Sarmasarkar's adversarial upper theorem and He et al.'s lower theorem. |
| 2. Native ML problem | PASS | Same private recommendation/bandit interface; no assumption is removed or added to manufacture the gap. |
| 3. No direct theorem collision | PASS | The stochastic `sqrt(T)+1/epsilon` theorem and adversarial GLM upper do not supply a matching adversarial result; this is an interface comparison, not a non-hit novelty claim. |
| 4. No hidden oracle/unobservable condition | PASS | Data are current action sets/features and selected rewards. A qualifying result may not assume the context distribution, future contexts, or private sufficient statistics. |
| 5. Finite analyzable object | PASS | Finite horizon, finite action sets and bounded `d`-dimensional contexts give a finite transcript; fixed finite context families can isolate whether information weighting survives adversarial arrival. This identifies an analyzable object, not a probe design. |
| 6. Understanding beyond constants/polylogs | PASS | It asks whether privacy cost is additive in `T` or scales as `sqrt(T)`; that is an exponent/qualitative separation, not a logarithmic cleanup. |
| 7. At most one unstructured central breakthrough | PASS, LOW MARGIN | The lower theorem already exists and the adversarial bandit/planning scaffold already exists. A positive route has one central missing bridge: an online/adversarial analogue of distributional information-weighted private estimation strong enough for the bandit confidence analysis. A negative route instead needs one strengthened same-model privacy lower bridge. The audit does not require both routes to succeed. Risk: the positive bridge may secretly split into adaptive design and privacy-stability obligations; this must be tested at formulation audit. |
| 8. Two-sided scientific story | PASS | Positive: JDP is essentially free even under worst-case context arrival. Negative: adversarial context selection fundamentally changes privacy cost. Existing lower/upper endpoints make either branch interpretable. |
| 9. No historical hard-exclusion collision | PASS | Exact-string and state-ledger audit found no closed project lineage with this native JDP contextual-bandit interface. Historical no-revival rules remain intact. |
| 10. ICLR central-contribution floor | PASS | A source-exact exponent/qualitative boundary, efficient algorithm or matching impossibility, and comparison with stochastic contexts form a plausible central theory contribution. No credit is assigned before formulation. |

Disposition: `CLEARS RESIDUAL GATES — ENTER SOLE SURVIVOR SELECTOR`.

Maximum current scientific risk: Gate 7. A formulation audit must show that
the adversarial estimator-to-bandit lift is one central bridge rather than two
independent unsolved mechanisms.

## B1-OP02 — Full two-nuisance structure-agnostic minimax risk

Residual: close the full four-budget upper/lower bracket beyond the regime
where the propensity nuisance is unlearnable.

| Fatal gate | Result | Evidence/reason |
|---|---|---|
| 1. Complete original and residual quantifiers | **FAIL** | Official Eq. (8) uses squared loss; Gu 2026 Eq. (A.2) uses absolute loss, while both display `n^-1/2` baselines. No authoritative correction fixes which is controlling. Choosing one would be a result-relevant reformulation, forbidden in B1. |
| 2. Native ML problem | NOT REACHED | The intended four-budget question is native, but cannot cure Gate 1. |
| 3. No collision | NOT REACHED | No resolving collision was found; non-hit has no effect. |
| 4. No hidden oracle | NOT REACHED | The official estimator can access tailored black-box models and budgets; a future audit would need to keep that exact grant. |
| 5. Finite analyzable object | NOT REACHED | Not evaluated after fatal Gate 1. |
| 6. Beyond constants/polylogs | NOT REACHED | Intended gap is rate-structural; loss repair alone is below the paper floor. |
| 7. One central bridge | NOT REACHED | Gu 2026 explicitly leaves full Appendix A.1 nonmatching. |
| 8. Two-sided story | NOT REACHED | — |
| 9. Historical exclusion | NOT REACHED | — |
| 10. ICLR floor | NOT REACHED | — |

Disposition: `REJECT FROM SELECTOR — SOURCE-INTERFACE QUANTIFIER FAILURE`.
This does not scientifically kill the intended semiparametric question.

## B1-OP03 — General noisy zero-sum game characterization

Residual: obtain a source-standard fixed-confidence epsilon-NE algorithm and
matching general-game `H1,H2` necessity/sufficiency characterization.

| Fatal gate | Result | Evidence/reason |
|---|---|---|
| 1. Complete original and residual quantifiers | PASS | Official pp. 1–2 fix the noisy query model, standard epsilon-NE, confidence and general game class. |
| 2. Native ML problem | PASS | Pure exploration in noisy games is native and unchanged. |
| 3. No direct theorem collision | PASS | Jiang--Zhang is an upper theorem on expected-output closeness/suboptimality; ancestors are restricted. No source-exact resolving theorem was identified. |
| 4. No hidden oracle | PASS WITH RISK | The source grants only noisy entry queries. Jiang's mixed-integer parameter-estimation oracle cannot be silently made free in a future computational claim. |
| 5. Finite analyzable object | PASS | Any fixed finite payoff matrix is finite; small mixed/nonunique games can expose support/degeneracy geometry. |
| 6. Beyond constants/polylogs | PASS | A complete instance-dependent characterization changes sample allocation and understanding. |
| 7. At most one unstructured central breakthrough | **FAIL** | The current frontier separately lacks (i) a general intrinsic hardness characterization stable under nonuniqueness/degeneracy, (ii) a source-standard adaptive algorithm attaining it, and (iii) a same-model matching change-of-measure lower theorem. Jiang supplies useful upper machinery but does not make (i) or (iii) routine; its expected-output target also needs an independent high-probability conversion or new algorithm. |
| 8. Two-sided story | NOT REACHED | A broad upper/lower story exists, but it does not cure the multiple-breakthrough failure. |
| 9. Historical exclusion | NOT REACHED | — |
| 10. ICLR floor | NOT REACHED | Full success would clear; bounded current allocation does not. |

Disposition: `REJECT FROM SELECTOR — MULTIPLE-INDEPENDENT-BREAKTHROUGH FAILURE`.
The official problem remains open; it is not scientifically killed.

## Selector input

Exactly one residual passes all ten gates: `B1-OP01`. The frozen maximum of
one survivor is therefore not binding, and no cross-survivor ranking is
needed.
