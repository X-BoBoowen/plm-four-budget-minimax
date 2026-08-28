# Phase 2R6 Tension Inventory

**Status:** synthesis substrate only; no item is selected and no item receives
novelty credit.  Sources are keyed to `literature/references.bib` and the
Round-6 source ledger.  Fourteen tensions were extracted after the protocol
freeze; the ceiling was eighteen.

## T6-01 — Does an optimizer change a scaling exponent or only a prefactor?

1. **Tension ID:** `T6-01`.
2. **ML phenomenon:** Muon/Shampoo-like preconditioning can have a large
   small-scale advantage, yet the advantage may attenuate as scale grows.
3. **Source/Theorem A:** Ramani--Jain report optimizer-dependent fitted
   exponents in random-feature regression and explicitly label their spectral
   proposition informal (`ramani2026optimizerdependence`).
4. **Source/Theorem B / missing explanation:** Volkova et al. obtain stable
   fits by sharing exponents and assigning optimizer-specific rescaling factors
   (`volkova2026robustscalingoptimizers`); their quadratic theorem fixes GD and
   derives the exponent from the weighted spectrum.
5. **Native input/access:** training feature matrix, labels, optimizer update
   rule/preconditioner, compute schedule and held-out loss; no hidden teacher or
   population eigensystem is supplied to the practitioner.
6. **Exact tension:** the same practical comparison is currently explained as
   either exponent change or constant-factor rescaling.
7. **Not a false observation-model contradiction:** both claims concern
   optimizer comparisons under matched data/model/compute sweeps; the proposed
   theorem places both inside one spectral regression access model.
8. **Most dangerous collision:** the closed-form future-work line in
   `ramani2026optimizerdependence`, plus Bach-style exact asymptotics and
   Bordelon et al.'s random-feature dynamics.
9. **Possible controlling quantity:** the regular-variation index of the
   *observable label-weighted effective spectral measure* after applying the
   optimizer's spectral filter, not the covariance tail alone.
10. **Smallest microcosm:** proportional Gaussian linear/random-feature
    regression with a clipped power preconditioner and a power-law source.
11. **Paper-level theorem possible?:** yes—Type B/D if it gives necessity,
    sufficiency, matching negative families and the exponent/prefactor phase
    transition.
12. **Central bridge:** a deterministic-equivalent/Tauberian theorem for a
    sample-dependent preconditioned spectral filter.
13. **Bounded kernel:** derive the exact exponent diagram in a commuting
    regularly-varying family and test one noncommuting two-block family where
    covariance and sample preconditioner eigenvectors disagree.
14. **Historical reopening risk:** low; no prior project ID studied neural
    scaling exponents under optimizer preconditioning.
15. **Preliminary disposition:** advance to raw synthesis and collision audit.

## T6-02 — Optimizer-dependent neural collapse: examples or a boundary?

1. **Tension ID:** `T6-02`.
2. **ML phenomenon:** coupled and decoupled weight decay yield qualitatively
   different terminal class geometry.
3. **Source/Theorem A:** standard unconstrained-feature analyses make simplex
   ETF solutions global optima (`zhou2022nclandscape`).
4. **Source/Theorem B / missing explanation:** Zhao et al. prove different NC0
   dynamics for SGD and SignGD proxies of Adam/AdamW and show that decoupled
   adaptive decay can block a necessary collapse condition
   (`zhao2026optimizerchoice`).
5. **Native input/access:** labeled training sample, objective, explicit
   optimizer state and the placement of weight decay.
6. **Exact tension:** endpoint examples exist, but no inspected theorem gives
   an iff boundary over a native class of preconditioned updates.
7. **Not a false observation-model contradiction:** both are terminal-training
   statements in supervised classification; the proposed restriction would use
   the same balanced unconstrained-feature model.
8. **Most dangerous collision:** `zhao2026optimizerchoice` already owns the
   central optimizer-choice explanation and an NC0 necessary condition.
9. **Possible controlling quantity:** the update operator's observable action
   on the common-class and centered-class subspaces, including the coupling of
   regularization.
10. **Smallest microcosm:** three-class unconstrained features with a
    two-parameter equivariant preconditioner and mixed coupled/decoupled decay.
11. **Paper-level theorem possible?:** only if a complete attractor boundary,
    rates and a noncollapse regime follow; a list of optimizers is insufficient.
12. **Central bridge:** quotient the update to class-Gram dynamics and build a
    strict Lyapunov gap.
13. **Bounded kernel:** exact fixed-point and stability classification for the
    three-class two-parameter family.
14. **Historical reopening risk:** low as an object, but severe current-work
    collision risk.
15. **Preliminary disposition:** advance to raw synthesis; likely G12 kill.

## T6-03 — First-order gradient similarity versus finite-step forgetting

1. **Tension ID:** `T6-03`.
2. **ML phenomenon:** similar gradients predict transfer locally, while
   curvature and low-rank bias can turn later updates adversarial to old tasks.
3. **Source/Theorem A:** current gradient-similarity work gives a local
   first-order mechanism (`yang2026gradientsimilarity`, Round-6 ledger).
4. **Source/Theorem B / missing explanation:** curvature/alignment analyses and
   exact deep-linear dynamics show path-dependent forgetting outside the local
   regime (`peng2025implicitadversariality`; existing continual-learning map).
5. **Native input/access:** task batches, parameters, gradients and optionally
   Hessian-vector products at visited iterates.
6. **Exact tension:** initial gradient alignment can have the wrong sign for
   finite-horizon retention.
7. **Not a false contradiction:** the time horizon, not the data interface, is
   the differentiating quantifier.
8. **Most dangerous collision:** NTK-overlap, deep-linear and two-layer exact
   forgetting dynamics already provide task-similarity boundaries.
9. **Possible controlling quantity:** curvature-transported gradient overlap
   along the realized path.
10. **Smallest microcosm:** two sequential quadratic/deep-linear tasks.
11. **Paper-level theorem possible?:** superficially Type D/E.
12. **Central bridge:** turn a path-ordered transport functional into native
    finite-horizon upper/lower retention bounds.
13. **Bounded kernel:** two-task, rank-two exact dynamics.
14. **Historical reopening risk:** high—the ordered-product mechanism is
    materially adjacent to forbidden `R2-G03`.
15. **Preliminary disposition:** delete; standard path identity plus a second
    representation bridge and historical reopening.

## T6-04 — Verification prevents versus precipitates recursive model collapse

1. **Tension ID:** `T6-04`.
2. **ML phenomenon:** filtering synthetic data may stabilize quality while
   deleting rare modes.
3. **Source/Theorem A:** Feng et al. and Yi et al. give positive regimes for
   verifier-guided retraining (`feng2025verification`; `yi2025verification`).
4. **Source/Theorem B / missing explanation:** Qiao et al. directly prove that
   biased sample selection accelerates tail collapse and induces power-law
   diversity decay (`qiao2026selectioncollapse`).
5. **Native input/access:** generated samples, verifier scores and finite real
   reference silos.
6. **Exact tension:** scalar quality improvement can coexist with diversity
   collapse.
7. **Not a false contradiction:** both concern filtered recursive training; the
   verifier reference coverage is the regime variable.
8. **Most dangerous collision:** `qiao2026selectioncollapse`.
9. **Possible controlling quantity:** tail-retention operator or verifier
   conditional recall across modes.
10. **Smallest microcosm:** a finite mixture recursion with biased acceptance.
11. **Paper-level theorem possible?:** yes in principle, Type B/D.
12. **Central bridge:** nonlinear selection operator spectral radius.
13. **Bounded kernel:** exact three-mode recursion.
14. **Historical reopening risk:** low.
15. **Preliminary disposition:** delete—2026 direct collision occupies the
    reversal, controlling mechanism and negative regime.

## T6-05 — Unsupervised TTA safety versus a small label budget

1. **Tension ID:** `T6-05`.
2. **ML phenomenon:** unlabeled adaptation can silently degrade, whereas sparse
   labels can stabilize or monitor deployment.
3. **Source/Theorem A:** TTA pitfalls and parameter-dynamics sources in the
   global map.
4. **Source/Theorem B / missing explanation:** active TTA already incorporates
   a limited test-label budget with a learning guarantee
   (`gui2024activetta`); Schirmer et al. give adaptive risk monitoring
   (`schirmer2025monitoringtta`).
5. **Native input/access:** streaming features, model updates and an explicit
   label-query budget.
6. **Exact tension:** when labels should be spent on adaptation versus stopping.
7. **Not a false contradiction:** the query budget is explicitly common.
8. **Most dangerous collision:** active TTA plus sequential monitoring.
9. **Possible controlling quantity:** disagreement-weighted risk confidence
   radius per queried label.
10. **Smallest microcosm:** drifting two-component classification stream.
11. **Paper-level theorem possible?:** Type B/E only with a matching boundary.
12. **Central bridge:** jointly couple adaptive updates and anytime-valid risk.
13. **Bounded kernel:** exact two-state drift and stopping problem.
14. **Historical reopening risk:** medium; previous TTA intake found monitoring
   and access mismatch.
15. **Preliminary disposition:** delete—occupied interface and a second bridge
    between selection and adaptation.

## T6-06 — Weight-space merging versus function-space calibration

1. **Tension ID:** `T6-06`.
2. **ML phenomenon:** weight geometry can predict mergeability poorly, while
   unlabeled function matching can calibrate coefficients.
3. **Source/Theorem A:** task arithmetic, loss-landscape geometry and
   permutation-alignment sources in the global map.
4. **Source/Theorem B / missing explanation:** Dalili--Mahdavi explicitly cast
   merging as multi-teacher distillation on scarce unlabeled data and connect KL
   calibration to excess risk (`dalili2025multiteachermerging`).
5. **Native input/access:** pretrained checkpoints and unlabeled calibration
   inputs; no source training data or target labels.
6. **Exact tension:** parameter proximity is not function agreement.
7. **Not a false contradiction:** the candidate would use the same checkpoint
   plus calibration interface.
8. **Most dangerous collision:** `dalili2025multiteachermerging` and FeatCal.
9. **Possible controlling quantity:** teacher disagreement covariance on
   calibration inputs.
10. **Smallest microcosm:** two linear teachers with a shared unlabeled design.
11. **Paper-level theorem possible?:** Type A in principle.
12. **Central bridge:** identify downstream excess risk without target labels.
13. **Bounded kernel:** finite Gaussian teachers.
14. **Historical reopening risk:** high; Round 3 already closed a weight-only
    identifier for lack of native risk information.
15. **Preliminary disposition:** delete—direct function-space calibration work
    and the residual needs a new identifiability theorem.

## T6-07 — LoRA rank, scaling and the lazy/feature-learning transition

1. **Tension ID:** `T6-07`.
2. **ML phenomenon:** LoRA can behave lazily or learn features depending on
   initialization, scale and rank.
3. **Source/Theorem A:** `dayi25a` locates low-rank fine-tuning
   between lazy and feature-learning regimes.
4. **Source/Theorem B / missing explanation:** Stable-LoRA gives explicit
   self-stability conditions and an early shrinkage intervention
   (`wu2026stablelora`); other 2025--2026 work proves convergence and scaling
   effects.
5. **Native input/access:** frozen base weights, LoRA factors, gradients and
   hyperparameters.
6. **Exact tension:** rank alone does not determine the training regime.
7. **Not a false contradiction:** all variables occur in the same LoRA update.
8. **Most dangerous collision:** current feature-stability and scaling-factor
   theorems.
9. **Possible controlling quantity:** factor-balance and tangent-to-feature
   drift ratio.
10. **Smallest microcosm:** rank-one deep-linear LoRA.
11. **Paper-level theorem possible?:** Type B/E only with sharp upper/lower
    across ranks.
12. **Central bridge:** couple factor balancing to representation drift.
13. **Bounded kernel:** exact rank-one dynamics.
14. **Historical reopening risk:** medium; prior intake already mapped this
    transition.
15. **Preliminary disposition:** delete—current direct theory and a rank-one
    kernel would not decide the nonlinear paper claim.

## T6-08 — Sparse-dictionary identifiability versus causal control

1. **Tension ID:** `T6-08`.
2. **ML phenomenon:** an SAE may reconstruct and sparsify activations without
   providing stable interventions.
3. **Source/Theorem A:** identifiable-SAE and SAEBench sources in the global
   map.
4. **Source/Theorem B / missing explanation:** a current intervention-aware SAE
   search lead optimizes causal behavior directly (Round-6 source/search ledger;
   metadata not trusted enough for a BibTeX claim).
5. **Native input/access:** activations, trained decoder and model outputs under
   permitted interventions.
6. **Exact tension:** dictionary recovery is neither necessary nor sufficient
   for downstream controllability.
7. **Not a false contradiction:** control queries are declared as part of the
   native interface.
8. **Most dangerous collision:** intervention-aware SAEs and causal abstraction
   metrics.
9. **Possible controlling quantity:** reachable output cone of decoder
   directions under the local model Jacobian.
10. **Smallest microcosm:** a linear decoder followed by a piecewise-linear
    readout.
11. **Paper-level theorem possible?:** Type D in principle.
12. **Central bridge:** lift local reachable cones to stable nonlinear
    interventions.
13. **Bounded kernel:** exact polyhedral cone classification.
14. **Historical reopening risk:** low.
15. **Preliminary disposition:** delete—linear kernel is standard geometry and
    nonlinear lift is an independent second breakthrough.

## T6-09 — Sequential self-correction versus correlated verifier error

1. **Tension ID:** `T6-09`.
2. **ML phenomenon:** more samples/revisions can plateau or worsen when errors
   are correlated.
3. **Source/Theorem A:** test-time compute scaling and inverse-scaling sources
   in F02.
4. **Source/Theorem B / missing explanation:** Best-of-Majority already gives a
   minimax strategy under heterogeneous samples; 2026 sequential reward-filter
   work studies correlated filtering limits.
5. **Native input/access:** candidate answers and verifier scores.
6. **Exact tension:** sequential feedback does not create independent evidence.
7. **Not a false contradiction:** common score-query interface can be stated.
8. **Most dangerous collision:** `di2026bestofmajority` plus current sequential
   filtering.
9. **Possible controlling quantity:** conditional error-correlation spectrum.
10. **Smallest microcosm:** finite exchangeable answer/score model.
11. **Paper-level theorem possible?:** Type B.
12. **Central bridge:** partial identification of dependence from scores.
13. **Bounded kernel:** finite moment problem.
14. **Historical reopening risk:** fatal; it reopens closed `G02`.
15. **Preliminary disposition:** delete.

## T6-10 — Performative feedback versus identifiable interventions

1. **Tension ID:** `T6-10`.
2. **ML phenomenon:** decisions change the data distribution, but passive
   observations do not identify the response map.
3. **Source/Theorem A:** performative stability/convergence sources in the
   global map.
4. **Source/Theorem B / missing explanation:** randomized interventions,
   bandit-feedback reparameterizations and performative regret already recover
   identifiable effects under declared query models.
5. **Native input/access:** decisions and their realized outcomes; optional
   randomized action instrument.
6. **Exact tension:** a minimal intervention rank might separate learnable from
   unlearnable response maps.
7. **Not a false contradiction:** only if one fixed intervention model is used.
8. **Most dangerous collision:** anticipation/randomization and bandit
   performative prediction theorems.
9. **Possible controlling quantity:** rank of the induced response operator.
10. **Smallest microcosm:** finite-action linear response.
11. **Paper-level theorem possible?:** Type A/C.
12. **Central bridge:** common-interface necessity and sufficiency.
13. **Bounded kernel:** finite response matrices.
14. **Historical reopening risk:** high; Round-3 `R3-S04` closed an adjacent
    observable-decomposition program.
15. **Preliminary disposition:** delete—crowded direct theory and reopening.

## T6-11 — Neural-operator discretization invariance versus aliasing

1. **Tension ID:** `T6-11`.
2. **ML phenomenon:** an operator architecture may be resolution-transferable
   in representation yet still incur discretization/aliasing error.
3. **Source/Theorem A:** representation-equivalent neural operators.
4. **Source/Theorem B / missing explanation:** impossibility and mismatch-error
   results already characterize failures of continuous discretization.
5. **Native input/access:** sampled functions on declared grids and an
   architecture evaluated across grids.
6. **Exact tension:** representation equivalence is weaker than statistical
   transfer.
7. **Not a false contradiction:** a common grid-sampling channel can be fixed.
8. **Most dangerous collision:** existing alias-free, impossibility and
   discretization-error theorems in the Round-4 ledger.
9. **Possible controlling quantity:** unresolved spectral mass modulo the grid.
10. **Smallest microcosm:** Fourier-diagonal linear operator on two grids.
11. **Paper-level theorem possible?:** Type B.
12. **Central bridge:** indistinguishable continuous functions with matched
    grid traces and matching upper reconstruction.
13. **Bounded kernel:** exact two-grid Fourier alias family.
14. **Historical reopening risk:** high; Round-4 intake already audited this
    family.
15. **Preliminary disposition:** delete—direct collision or standard sampling
    theorem in the only terminable microcosm.

## T6-12 — Marginal conformal validity versus usefulness under shift

1. **Tension ID:** `T6-12`.
2. **ML phenomenon:** distribution-free coverage can survive arbitrary shift
   only by producing uninformative sets, while distribution-informed methods
   regain efficiency.
3. **Source/Theorem A:** arbitrary-distribution validity in F08.
4. **Source/Theorem B / missing explanation:** weighted, online and audited
   conformal risk-control results already trade information for efficiency.
5. **Native input/access:** calibration examples, online covariates and declared
   density/audit access.
6. **Exact tension:** validity alone cannot define deployable usefulness.
7. **Not a false contradiction:** the access model would need to fix what shift
   information is provided.
8. **Most dangerous collision:** informativeness and training-conditional regret
   theorems already in the map.
9. **Possible controlling quantity:** observable shift-information radius.
10. **Smallest microcosm:** finite labels and a two-state covariate shift.
11. **Paper-level theorem possible?:** Type A/B.
12. **Central bridge:** matching efficiency lower and upper bounds.
13. **Bounded kernel:** finite LP/dual.
14. **Historical reopening risk:** medium; earlier mapping already isolated this
    access dependence.
15. **Preliminary disposition:** delete—standard robust-testing reduction or
    direct neighbor collision.

## T6-13 — Weak-to-strong expansion versus inevitable linear-model gains

1. **Tension ID:** `T6-13`.
2. **ML phenomenon:** weak supervision sometimes elicits stronger capability,
   but explanations differ between expansion, random features and linear
   margins.
3. **Source/Theorem A:** Burns et al. and expansion sources.
4. **Source/Theorem B / missing explanation:** random-feature and linear-model
   results already give distinct positive mechanisms.
5. **Native input/access:** weak labels, unlabeled features and student class.
6. **Exact tension:** there is no common observable boundary across the three
   regimes.
7. **Not a false contradiction:** it becomes false unless the regimes share a
   feature/label channel.
8. **Most dangerous collision:** the three direct submodel boundaries.
9. **Possible controlling quantity:** student-visible conditional margin gain.
10. **Smallest microcosm:** Gaussian mixture with weak label noise.
11. **Paper-level theorem possible?:** Type A only after a new representation
    theorem.
12. **Central bridge:** unify incompatible feature regimes.
13. **Bounded kernel:** finite Gaussian mixture.
14. **Historical reopening risk:** fatal; Round-3 `R3-S02` already closed this
    formulation.
15. **Preliminary disposition:** delete.

## T6-14 — Invariance objectives versus causal representation recovery

1. **Tension ID:** `T6-14`.
2. **ML phenomenon:** invariant risk can fail to recover causal features without
   environment structure, while positive causal-representation theorems use
   grouped/interventional information.
3. **Source/Theorem A:** IRM limitation results in the global map.
4. **Source/Theorem B / missing explanation:** causal representation positives
   require declared environment, intervention or latent-factor structure.
5. **Native input/access:** observational samples and explicit environment IDs
   only if supplied.
6. **Exact tension:** the desired causal equivalence class is not identified by
   ordinary pooled risk.
7. **Not a false contradiction:** it is a false contradiction unless the access
   model is strengthened, which destroys the intended native setting.
8. **Most dangerous collision:** invariance-principle and IRM limitation
   theorems.
9. **Possible controlling quantity:** intervention-connectivity graph.
10. **Smallest microcosm:** linear Gaussian environments.
11. **Paper-level theorem possible?:** only under extra access already occupied.
12. **Central bridge:** observable environment discovery.
13. **Bounded kernel:** finite covariance tuples.
14. **Historical reopening risk:** fatal; Round 3 closed the same access gap.
15. **Preliminary disposition:** delete.

## Inventory outcome

- Extracted: **14** tensions.
- Deleted before raw-program status: **4** (`T6-09`, `T6-11`, `T6-13`,
  `T6-14`) because a forbidden historical reopening or direct standard
  reduction was already decisive.
- Forwarded to the ten-sketch raw synthesis: **10**.
- This count is descriptive, not a quota; no tension is itself a Program.
