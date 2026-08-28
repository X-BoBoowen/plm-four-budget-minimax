# Closest-Work Matrices

Updated 2026-08-08. These matrices compare objects, assumptions, result types and the exact remaining delta. “Delta” is `OUR INFERENCE`, not a bibliographic absence claim. Canonical metadata/links are in `references.bib` and reading depth is in `SOURCE_LEDGER.md`.

## G01 — Learned ICL algorithm switching under shift

| Work | Object / assumptions | Result and regime | Delta relative to G01 |
|---|---|---|---|
| Akyürek et al. 2211.15661 | Linear regression prompts; explicit transformer weights and trained-model probes | Constructions implement gradient and closed-form-style updates | Does not characterize robust switching learned by meta-optimization |
| Bai et al. 2306.04637 | ReLU attention; candidate algorithms; pre-test or validation selector | Provable in-context algorithm selection and sample complexity | Directly covers selection capability; train/test prior shift plus learned selector remains distinct |
| Li et al. 2506.05200 | Regular ICL maps and approximation/cover structure | Universal approximation construction | Expressivity does not select a rule or control shifted risk |
| Lu–Yu 2505.12138 | Specified cross-task linear prior/meta-training model | Learned prior and regularization | Strong collision; robustness beyond its task-prior regime is the delta |
| Wakayama–Suzuki 2026 submission | Heterogeneous task mixture; uniform-attention transformer | Finite-sample Bayes-gap/posterior-variance decomposition | Strong collision on mixtures; status and scope require full comparison |
| Shen et al. ICLR 2026 | Hölder regression on a manifold | Attention/kernel link and intrinsic-dimension rates | Covers nonlinear geometric tasks, not generic shift-stable selector learning |

**Neighboring formulations:** empirical Bayes, domain generalization and mixture-of-experts may restate the same risk problem. Collision risk: very high.

## G02 — Test-time compute benefit boundary

| Work | Object / assumptions | Result and regime | Delta relative to G02 |
|---|---|---|---|
| Merrill–Sabharwal 2310.07923 | Bounded transformer computation with explicit chain-of-thought | Expressivity/complexity characterization | Capacity result, not stochastic allocation with verifier error |
| Snell et al. 2408.03314 | Empirical proposal/verifier systems; difficulty-dependent allocation | Compute-optimal allocation can outperform parameter scaling | Positive frontier; common monotonicity conditions are not supplied |
| Geiping et al. 2502.05171 | Recurrent latent reasoning/depth | Mechanism for scaling inference depth | Architecture-specific and not a generic proposal-selection model |
| Wang et al. 2505.20522 | Large reasoning models across test-time scaling | Plateau evidence | Supplies one failure mode but not a causal characterization |
| Gema et al. 2507.14417 | Multiple test-time-compute strategies and benchmarks | Inverse-scaling evidence | Establishes phenomenon empirically; no general boundary theorem found |

**Neighboring formulations:** noisy top-$k$ selection, adaptive sampling, cascades, multiple testing and bandit allocation. Collision risk: very high.

## G03 — Stable identifiability with imperfect views

| Work | Object / assumptions | Result and regime | Delta relative to G03 |
|---|---|---|---|
| Zimmermann et al. 2102.08850 | Injective generator; uniform spherical latent; matched contrastive distribution | Latent recovery up to restricted transform | Exact, idealized single-view geometry; no partial/misaligned finite-view rate |
| von Kügelgen et al. 2106.04619 | Augmentations selectively alter style while retaining content | Content/style isolation | Augmentation semantics are assumed, not inferred under stochastic sharing |
| Daunhawer et al. 2303.09166 | Paired modalities with shared/private continuous latent blocks | Block-identifiability | Closest accepted result; limitations motivate stochastic/unknown-dimension extension |
| Gresele et al. 1905.06642 | Multiview nonlinear ICA with incomplete correspondences | Identifiability conditions/equivalence | High collision under a different community vocabulary |
| Yao et al. 2311.04056 | Causal multiview model with partial observability | Recovery under structured overlap | May cover pieces of missing-view structure, not contrastive finite-negative error |
| Cai et al. 2504.10143 | Structured cross-modal misalignment | Misalignment can add identifiable information | Changes the sign of “noise”; any gap must model informative and harmful misalignment |

**Neighboring formulations:** perturbation theory for nonlinear ICA and an anonymous ICLR 2026 near-identifiability manuscript may be decisive. Collision risk: very high.

## G04 — Finite-width kernel/feature crossover

| Work | Object / assumptions | Result and regime | Delta relative to G04 |
|---|---|---|---|
| Jacot et al. 1806.07572 | Infinite-width parameterization and gradient dynamics | NTK kernel limit | Reference lazy regime; finite-width crossover absent |
| Chizat et al. 1812.07956 | Differentiable models with scaling controlling laziness | Lazy-training characterization | Scale criterion is not a joint width/data/prediction boundary |
| Woodworth et al. 2002.09277 | Stylized homogeneous overparameterized models | Exact kernel/rich transition | Sharp antecedent; realism and multi-parameter scaling remain limited |
| Yang–Hu 2011.14522 | Infinite-width parameterizations | Dynamical dichotomy for feature learning | Does not locate continuous finite-width crossover |
| Bordelon et al. 2409.17858 | Structured feature model, typically MSE/SGD-style analysis | Feature-learning changes scaling laws | Predictive consequence, but limitations leave finite-width discrepancies |
| Bassetti et al. 2406.03260 | Finite-width Bayesian deep-linear/convolutional models | Exact width-dependent feature effects | Strong collision; joint optimizer/step-size boundary lies outside Bayesian setup |

**Neighboring formulations:** random-feature double scaling, tensor programs, dynamical mean field and finite-size corrections. Collision risk: high.

## G05 — Comparable diffusion/flow limits

| Work | Object / assumptions | Result and regime | Delta relative to G05 |
|---|---|---|---|
| Chen et al. 2209.11215 | Target distribution plus learned score error under weak data assumptions | Score-learning-to-sampling reduction | Error norm/function approximation is not matched to flow estimators |
| Benton et al. 2308.03686 | Diffusion with exact/approximate score; minimal distribution assumptions | Nearly ambient-$d$-linear convergence | Strong diffusion baseline but not singular-data comparison |
| Albergo et al. 2303.08797 | Stochastic interpolant linking flows and diffusions | Common construction/objective language | May collapse the comparison if errors translate tightly; must be checked |
| Lipman et al. 2210.02747 | Continuous normalizing flow via conditional vector-field regression | Flow-matching framework | Foundational objective, not end-to-end comparative minimax rate |
| Potaptchik et al. 2410.09046 | Diffusion under low-dimensional manifold hypothesis | Sharp linear intrinsic-dimension convergence | Closes broad diffusion-manifold formulation |
| Pi et al. ICML 2026 | Flow-matching transformers on linear-subspace data | Near-minimax intrinsic-dimension estimation/distribution rates | Closes broad flow-manifold formulation; only normalized comparison may remain |

**Neighboring formulations:** Schrödinger bridges, optimal transport, SDE/ODE numerical complexity and nonparametric vector-field estimation. Collision risk: very high.

## G06 — Adaptive conformal validity–informativeness

| Work | Object / assumptions | Result and regime | Delta relative to G06 |
|---|---|---|---|
| Gibbs–Candès 2106.00170 | Sequential nonstationarity with adaptive quantile update | Long-run adaptive coverage behavior | Informativeness/minimax set-size tradeoff not central |
| Gibbs–Candès 2208.08401 | Online prediction under arbitrary shifts | Calibration/local-regret-type guarantees | Closest arbitrary-shift validity; feedback-dependent set-size frontier remains distinct |
| Barber et al. 2202.13415 | Nonexchangeable data with weighting/structured departures | Coverage beyond exchangeability | Requires usable structure/weights; not an adaptive minimax lower bound |
| Angelopoulos et al. 2208.02814 | General monotone risk functionals | Conformal risk control | Could encode size-related loss, creating a reduction collision |
| Prinster et al. 2405.06627 | Arbitrary joint distribution; distribution-aware construction | Existence of conformal validity; general construction can be factorial | Validity is broad; efficient informative validity is the exact delta |

**Neighboring formulations:** selective classification, adversarial calibration and online convex optimization. Collision risk: high.

## G07 — Inherent Bellman error with an optimal comparator

| Work | Object / assumptions | Result and regime | Delta relative to G07 |
|---|---|---|---|
| Uehara–Sun 2107.06226 | Model-based offline RL under partial coverage | Pessimistic guarantees | Comparator/approximation dependence differs |
| Xie et al. 2106.06926 | Bellman-consistent pessimism with function classes | Offline policy guarantee under structural assumptions | May imply a bound under stronger closure, not the sharp IBE dependence |
| Foster et al. 2111.10919 | Offline RL with value-function approximation | Fundamental barriers/lower bounds | Establishes need for structure; not the optimal-comparator phase boundary |
| Jia et al. 2403.17091 | State aggregation and trajectory OPE | Aggregated-concentrability characterization | Resolves neighboring OPE question, not approximate policy optimization |
| Golowich–Moitra 2406.11686 | Linear approximation with inherent Bellman error | Square-root-order upper/lower bounds; optimal-comparator issue stated | Direct anchor: determine when/if stronger comparator geometry changes exponent |
| Zanette et al. 2020 | Same low-IBE family, online interaction | Linear unsquared-IBE online regret term and matching lower bound | Data acquisition is active; does not map to fixed offline single-policy coverage |
| Munos–Szepesvári 2008 | FVI with generative access and all-policy future-state concentrability | Linear unsquared inherent-residual propagation | Stronger access/coverage removes the target interaction |
| Zanette–Wainwright–Brunskill 2021 | Offline actor–critic under Bellman restricted closedness | Linear unsquared closure-error term | Closure quantifies over all actor policies and is strictly stronger than low IBE |
| Zhou 2024 | Sparse/factored reward-relevant offline FQI | Linear in root $L_2$ Bellman error | Squared-error notation plus stronger causal/factorization structure |
| Liu–Snyder–Wei 2602.12107 | Exact $Q^\star$ approximation and optimal-policy density-ratio coverage | Exact-realizability hardness / Ordec characterization | Gap-critical but incomparable: no positive-IBE exponent and different coverage geometry |

**Neighboring formulations:** Bellman completeness, Bellman rank, optimal-policy concentrability, approximate DP/FVI, policy completeness and offline-to-online learning. Phase 1.6 collision risk after theorem normalization: medium, with no closing theorem found under defensibly saturated coverage.

## G08 — Adaptive filtering and synthetic-data tails

| Work | Object / assumptions | Result and regime | Delta relative to G08 |
|---|---|---|---|
| Shumailov et al. 2305.17493 | Recursive generated-data replacement | Distributional forgetting/collapse | Baseline pathology; no adaptive verifier/refresh controller |
| Alemohammad et al. 2307.01850 | Self-consuming generative loops | MAD-style degradation | Empirical/theoretical feedback baseline |
| Dohmatob et al. 2402.07043 | Recursive distribution tails and real/synthetic mixing | Tail-scaling-law change and mixing effects | Closest tail object; selection is not an adaptive learned verifier |
| Dohmatob et al. 2402.07712 | Regression under recursive generated data | Exact/stylized collapse analysis | Tractable template, but tail filtering and refresh policy differ |
| Gerstgrasser et al. 2404.01413 | Accumulation of real plus synthetic data | Collapse need not occur under accumulation | Direct counterevidence to inevitability; verifier-dependent boundary remains |

**Neighboring formulations:** robust contamination, selective sampling, particle filters and Markov-chain stability. Collision risk: high.

## G09 — Preference recovery under joint misspecification

| Work | Object / assumptions | Result and regime | Delta relative to G09 |
|---|---|---|---|
| Rafailov et al. 2305.18290 | Bradley–Terry-style preferences; reference-regularized policy | DPO reparameterization | Baseline whose target can differ from ranking recovery |
| Azar et al. 2310.12036 | General preference link/objective family | ΨPO/IPO theory and misspecification analysis | Strong link-function collision; policy-dependent data/support must add a real delta |
| Chen et al. 2405.19534 | Pairwise preference learning with reference dependence | Ranking inconsistency/error result | Direct evidence that policy objective and ranking target differ |
| Cho et al. 2505.06273 | Comparisons augmented with policy labels | Corrects likelihood mismatch caused by preference-only information | Direct remedy/counterevidence; partial labels/support remain possible axes |
| Lv et al. 2506.22578 | RLHF objectives and contrastive-learning formulation | Structural link/equivalence | Cross-community collision; a loss-level observation is insufficient |

**Neighboring formulations:** discrete-choice econometrics, learning to rank, dueling bandits, off-policy evaluation and positive-unlabeled learning. Collision risk: very high.

## Audit conclusion

Historical Phase 1 conclusion: G07 had the most specific unresolved delta but was not yet ready for Idea Generation. Phase 1.6 supersedes that conclusion for G07 only; the other eight gaps remain unchanged.

## Phase 1.6 terminal superseding closest-work matrix

| Gap | New decisive work(s) | Normalized result relation | Final disposition |
|---|---|---|---|
| G01 | Goddard et al., ICML 2025; Lu--Yu 2025; Wakayama--Suzuki 2026 | direct OOD-task phenomenon plus trained-prior/Bayes-gap coverage; exact trained selector conjunction remains but is incremental | `DEMOTE` |
| G02 | Di et al., ICLR 2026, Thms. 4.1--6.1 | direct non-monotone/degrading BoN lower bound and minimax-optimal scaling-monotone alternative | `CLOSED/KILL` |
| G03 | Lyu--Fu, ICML 2022; Sun et al., NeurIPS 2025; Nelson et al., ICLR 2026; Han et al. 2026 | finite-sample, misalignment and near-identifiability axes all covered; only stacked tuple remains | `CLOSED/KILL` |
| G04 | Ben Arous et al. 2508.03688; Girardin et al. 2606.28242 | direct joint width--sample--optimizer/test-risk scaling in quadratic networks | `CLOSED/KILL` |
| G05 | Albergo et al.; Potaptchik et al.; Pi et al.; Damsholt et al. | common interpolant path plus sharp branch-specific manifold rates; residual is normalization | `CLOSED/KILL` |
| G06 | Zecchin 2501.11413; Hu 2512.07770; Liang 2602.16537; Zhou 2606.14909 | literal static inefficiency, online quantile regret, minimax coverage regret and audited unknown-shift validity jointly exhaust substantive axes | `CLOSED/KILL` |
| G07 | Golowich--Moitra, RLJ/RLC 2024; Munos/FVI; Zanette low-IBE/actor--critic; Zhou 2024; Liu--Snyder--Wei 2026; full seven-work forward census | no mapped theorem retains positive anchor IBE, fixed offline data, globally optimal comparator and only feature single-policy coverage; proof/value audits pass | `SURVIVE-TO-IDEA-GENERATION` |
| G08 | Feng et al., ICLR 2025; Fu et al., NeurIPS 2025; Yi et al. 2510.16657 | verification conditions, finite-sample prevention and long-run contraction directly cover recursion | `CLOSED/KILL` |
| G09 | Cho et al., ICML 2025; contextual-dueling results; Tse et al., RLJ 2025 | collection-policy, feedback regret and safe-improvement axes covered; joint triple misspecification is artificial | `CLOSED/KILL` |

This table supersedes the preceding Phase 1 conclusion but preserves it for audit history.
