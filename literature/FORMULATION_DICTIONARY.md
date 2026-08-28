# Formulation Dictionary

Phase 1.5 schema frozen on 2026-08-08. The purpose is to compare mathematical results, not keyword overlap. Every relation must be one of: `EQUIVALENT`, `STRICTLY-STRONGER`, `STRICTLY-WEAKER`, `INCOMPARABLE`, or `ADJACENT-ONLY`.

## Translation rules

- **Same name, different definition:** retain both definitions and do not infer collision.
- **Different names, mathematically equivalent:** exhibit the mapping between objects, information sets, metric and rate before marking `EQUIVALENT`.
- **Strict containment:** identify which assumptions or guarantee make one theorem stronger; fewer assumptions alone do not imply a stronger conclusion.
- **Incomparable:** use when either assumptions or conclusions cross, including different comparators or conditional versus marginal metrics.
- **Metric-only difference:** normalize units, conditioning and horizon before comparing rates; otherwise mark `INCOMPARABLE`.
- **Artificial residual:** if a gap survives only by adding a bespoke shift, feedback or support restriction that has no independent ML justification, it fails triage.

## G01 — Learned ICL selector under task-prior shift

| Field | Frozen formulation |
|---|---|
| Mathematical object | Meta-trained predictor mapping a prompt to a prediction or to a selector over estimators |
| Data/access model | Training tasks sampled from a meta-distribution; prompt examples from a task; test meta-distribution may differ |
| Hypothesis class | Finite-capacity transformer or explicitly comparable meta-learner |
| Realizability/misspecification | Candidate estimators may be realizable; meta-distribution or prior may be misspecified at test time |
| Shift/noise/dependence | Shift in task mixture/prior/support, separated from within-task covariate shift |
| Comparator | Oracle estimator or Bayes/meta-risk minimizer with stated knowledge of the test task family |
| Metric | Expected excess prediction risk across test tasks and prompts |
| Bound scale | Dependence on number of training tasks, prompt length, capacity and shift magnitude |
| Computation | Training algorithm must be specified; expressivity-only constructions are not equivalent |
| ML consequence | When ICL adapts by stable algorithm choice rather than matched-prior interpolation |
| Equivalent terms | learning-to-learn under environment shift; empirical-Bayes model selection; heterogeneous task-mixture adaptation |
| Near but non-equivalent | transformer universal approximation; constructed algorithm simulation; ordinary covariate shift within one task |

## G02 — Test-time compute with imperfect selection

| Field | Frozen formulation |
|---|---|
| Mathematical object | Adaptive policy that samples correlated candidate traces/answers and chooses using a noisy score |
| Data/access model | Conditional generator plus evaluator observations; optional stopping/allocation across instances |
| Hypothesis class | Proposal kernels, evaluator/score classes and allocation policies |
| Misspecification | Evaluator ranking error or calibration error relative to correctness/utility |
| Dependence/feedback | Candidates may share ancestry or conditioning; selection changes observed score distribution |
| Comparator | Fixed compute policy or oracle allocation with explicit information advantage |
| Metric | Expected final utility/error as a function of compute; regret to an oracle allocator |
| Bound scale | Candidate count, correlation, evaluator error, instance difficulty and stopping budget |
| Computation | Sampling and evaluator calls counted separately |
| ML consequence | Conditions under which extra inference compute helps, saturates or harms |
| Equivalent terms | best-of-n with noisy rewards; ranking and selection; adaptive sampling; budgeted search with imperfect evaluation |
| Near but non-equivalent | chain-of-thought expressivity; recurrent-depth capacity; empirical scaling curves without a stochastic guarantee |

## G03 — Near-identifiability with imperfect multimodal views

| Field | Frozen formulation |
|---|---|
| Mathematical object | Encoders of multiple noisy/partial views and the latent equivalence class they recover |
| Data/access model | Paired or partially paired observations from shared/private latent variables |
| Hypothesis class | Nonlinear encoders/decoders or contrastive representation class |
| Identifiability assumptions | Injectivity, conditional independence, factor dimensions, overlap/connectivity and augmentation semantics |
| Noise/dependence | Pairing error, stochastic sharing, measurement noise, missingness and finite negatives |
| Comparator | Ground-truth latent representation modulo an explicitly stated transformation group |
| Metric | Distance to equivalence class, latent recovery loss or downstream-identifying risk |
| Bound scale | Sample size, mispairing/noise level, negatives and condition numbers |
| Computation | Population identifiability is distinct from algorithmic recovery |
| ML consequence | Stability and semantic recoverability of multimodal/SSL representations |
| Equivalent terms | multiview nonlinear ICA; errors-in-variables latent recovery; perturbation-stable block identifiability |
| Near but non-equivalent | downstream linear separability; encoder agreement across random seeds; objective alignment alone |

## G04 — Joint finite-width feature-learning crossover

| Field | Frozen formulation |
|---|---|
| Mathematical object | Trained network dynamics and predictor under coupled width/sample/initialization/step-size limits |
| Data/access model | Supervised samples from a stated teacher/data model |
| Hypothesis class | Two-layer/deep network with specified parameterization and optimizer |
| Realizability | Teacher/student match and noise must be stated; Bayesian posterior is distinct from gradient training |
| Scaling conditions | Width $m$, sample $n$, dimension $d$, initialization scale and learning rate taken jointly |
| Comparator | NTK/random-feature predictor, rich/mean-field predictor or Bayes optimum |
| Metric | Feature movement plus a prediction/generalization observable; movement alone is insufficient |
| Bound scale | Joint phase boundary and excess risk/scaling exponent |
| Computation | Training time/steps and optimizer scaling included |
| ML consequence | When kernel approximations fail for prediction at finite width |
| Equivalent terms | double scaling; finite-size corrections; lazy-rich transition; feature-learning scaling law |
| Near but non-equivalent | infinite-width parameterization dichotomy; finite-width Bayesian calculation; representation movement without test-risk effect |

## G05 — Diffusion versus flow on a common singular-data problem

| Field | Frozen formulation |
|---|---|
| Mathematical object | Stochastic reverse diffusion and deterministic flow using learned score/vector fields |
| Data/access model | Same low-dimensional/singular target class and sample access |
| Hypothesis class | Matched score and velocity estimator classes/capacities |
| Regularity | Support geometry, smoothing/noising, time regularity and estimator norm stated identically where possible |
| Noise/dependence | Statistical field-estimation error plus numerical integration/discretization |
| Comparator | Minimax optimum over algorithms with the same oracle/data information |
| Metric | Same terminal distribution distance and confidence convention |
| Bound scale | Sample size, intrinsic/ambient dimension, accuracy and number of function evaluations |
| Computation | Training estimation and sampling integration costs both counted |
| ML consequence | Regime in which method choice changes attainable error/cost |
| Equivalent terms | stochastic interpolants; probability flow ODE; transport/SDE complexity; score/vector-field estimation |
| Near but non-equivalent | separate convergence bounds with different norms, target classes or oracle scores |

## G06 — Adaptive conformal validity and informativeness

| Field | Frozen formulation |
|---|---|
| Mathematical object | Sequential prediction-set rule with validity/risk constraint and set-size or excess-size objective |
| Data/access model | Online observations; distinguish exogenous shift, known/estimated covariate shift and decision-induced feedback |
| Hypothesis class | Conformal score/threshold rules, weighted CRC/OCP algorithms and audited predictors |
| Realizability | Distribution-ratio, drift or risk-model assumptions stated explicitly |
| Shift/feedback | Covariate shift, arbitrary distribution sequence, training-conditional analysis, unknown shift and prediction-dependent transition are non-equivalent |
| Comparator | Best fixed/dynamic valid rule, oracle weighted rule or training-conditional optimum |
| Metric | Coverage/risk constraint plus cumulative set size, excess size or regret; marginal, conditional and time-average guarantees separated |
| Bound scale | Horizon, calibration size, shift budget, complexity and confidence parameters |
| Computation | Weight estimation, auditing and online update costs included when guaranteed |
| ML consequence | Whether sequential uncertainty remains useful rather than merely valid |
| Equivalent terms | online calibration with efficiency loss; conformal risk regret; selective prediction under drift |
| Near but non-equivalent | validity existence alone; coverage regret without size/risk utility; static weighted conformal under exogenous shift |

**Audit status:** Phase 1 confidence `medium` is retracted. All four mandated papers were inspected at theorem level. Final disposition: `CLOSED/KILL`; the residual requires artificial stacking of decision-induced feedback, literal set size and special set restrictions.

## G07 — Inherent Bellman error with an optimal-policy comparator

| Field | Frozen formulation |
|---|---|
| Mathematical object | Offline policy optimization with linear function approximation and inherent Bellman error $\varepsilon_{BE}$ |
| Data/access model | Offline transition data from distribution $D$ under the formal RLC 2024 coverage model |
| Hypothesis class | Linear action-value class and policies covered through $C_{D,\pi}$ |
| Misspecification | Inherent Bellman error exactly as defined in Golowich–Moitra, not generic model misspecification |
| Coverage | The paper’s $C_{D,\pi}$ coefficient; full coverage and optimal-policy coverage are separate regimes |
| Comparator | Policy $\pi$ in the guarantee; the unresolved fork imposes that this comparator is an optimal policy of the MDP |
| Metric | Value/suboptimality gap in the paper’s normalized finite-horizon setting |
| Bound scale | Linear versus square-root dependence on $\varepsilon_{BE}$ with horizon, coverage and statistical terms retained |
| Computation | Polynomial-time offline algorithm if supplied by the source theorem |
| ML consequence | Whether approximate representations incur qualitatively amplified policy error even relative to the true optimal policy |
| Equivalent terms | approximate Bellman completeness; misspecified offline RL; comparator-sensitive approximation error |
| Near but non-equivalent | offline OPE; state aggregation alone; a comparator that is not optimal; generic “data geometry” |

**Correction status:** Phase 1 wording “coverage/data geometry relative to an optimal comparator” is withdrawn as overbroad. The source-faithful fork is whether the paper’s $\sqrt{\varepsilon_{BE}}$ behavior changes when the lower-bound comparator is required to be an optimal policy.

**Audit status:** exact RLC/RLJ definitions and Theorems 3.1/4.1 were restored. No later closing theorem was found, but the absence audit is incomplete. Final disposition: `HOLD-UNVERIFIED`, not a survivor.

## G08 — Synthetic-data tails with adaptive filtering

| Field | Frozen formulation |
|---|---|
| Mathematical object | Recursion on data distributions with acceptance/filter kernel and real-data refresh |
| Data/access model | Each generation mixes retained real samples and accepted synthetic samples |
| Hypothesis class | Generator/estimator and verifier/acceptance family |
| Misspecification | Generator error and verifier false accept/reject rates must be parameterized |
| Dependence/feedback | Verifier may adapt to previous generations; refresh schedule may decay |
| Comparator | Original real distribution or target tail functional |
| Metric | Tail index, rare-event mass, divergence or downstream rare-class risk |
| Bound scale | Generations, refresh mass, verifier error and tail parameters |
| Computation | Sampling/filtering costs and accessible tail statistics |
| ML consequence | Conditions for preservation of rare modes under synthetic curation |
| Equivalent terms | adaptive contamination; sequential filtering; nonlinear distribution recursion; data-refresh process |
| Near but non-equivalent | unfiltered replacement; accumulation with perfect provenance; central-moment stability only |

## G09 — Preference learning under joint misspecification

| Field | Frozen formulation |
|---|---|
| Mathematical object | Utility/ranking/policy inferred from pairwise comparisons collected by a policy |
| Data/access model | Logged comparisons with exposure/collection policy and optional policy labels |
| Hypothesis class | Utility/reward class, link family and policy class |
| Misspecification | Preference link, reward class and reference-policy support treated separately |
| Dependence/feedback | Collection policy changes with learned policy; annotator heterogeneity may be present |
| Comparator | True utility ranking, best supported policy or regularized policy optimum—never conflated |
| Metric | Ranking error, utility identification set, policy regret or safe improvement |
| Bound scale | Comparisons, support/overlap, link error and policy drift |
| Computation | Optimization/estimation guarantee for the specified target |
| ML consequence | What preference optimization can reliably recover or improve under realistic logging |
| Equivalent terms | discrete choice under misspecification; contextual dueling; off-policy preference learning; partial identification |
| Near but non-equivalent | DPO objective equivalence; preference-only ranking under fixed sampling; contrastive-loss correspondence |
