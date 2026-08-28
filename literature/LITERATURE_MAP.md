# Literature Map

Passes 1–2 completed on 2026-08-08. This map separates results in sources from synthesis. Bibliographic identities and reading depth are auditable in `SOURCE_LEDGER.md`; gap candidates are in `GAP_LEDGER.md`.

## F01 — Transformer and in-context learning theory

1. **Phenomenon / practice motivation:** a fixed transformer adapts from prompt examples without parameter updates; the operational question is which estimator or algorithm it applies when tasks vary.
2. **Why the community cares:** ICL is a central interface for foundation models, and mistakes about its mechanism affect prompt design, meta-training and robustness claims.
3. **Strongest explanations:** constructed attention networks implement gradient or closed-form linear-regression updates (Akyürek 2211.15661; von Oswald 2212.07677), select among algorithms (Bai 2306.04637), and approximate broad ICL maps (Furuya 2408.01367; Li 2506.05200). Trained models can learn task priors/regularization (Lu 2505.12138).
4. **Main assumptions:** stylized regression/task distributions, explicit architectures/constructions, regularity or covering assumptions, and train/test task families that are often matched.
5. **Known boundaries:** the cited construction and approximation theorems give upper/expressivity guarantees; Shen et al. (ICLR 2026) give intrinsic-dimension rates for Hölder regression on manifolds.
6. **Theory–practice gap:** representability does not determine what gradient-based meta-training learns at finite width, or how it behaves under task-prior/support shift.
7. **Observational indistinguishability:** on in-distribution prompts, ridge, Bayes, gradient descent and other shrinkage rules can make nearly identical predictions.
8. **Conflicting-looking predictions:** universal expressivity permits many algorithms, while Bayesian/meta-learning analyses predict specific priors; these are compatible unless training selection is characterized.
9. **Missing sharp boundary (`OUR INFERENCE`):** conditions for stable learned algorithm switching under heterogeneous priors and train/test task shift, rather than capability alone.
10. **CPU fit:** high for analytic linear/task-mixture models and exhaustive small-dimensional checks.
11. **2026 timeliness:** very high; ICLR 2026 manifold and Bayesian-mixture results substantially narrow the space.
12. **Collision risk:** high because algorithm selection, priors, geometry and finite-sample Bayes decompositions are all active formulations.

## F02 — LLM reasoning and test-time computation

1. **Phenomenon / practice motivation:** additional sampled traces, verifier calls, recurrent depth or longer chains can improve, saturate or reduce answer quality.
2. **Why it matters:** inference compute is now a controllable resource, so a theory should guide when and where it is useful.
3. **Strongest explanations:** chain-of-thought increases expressivity/complexity capacity (Merrill–Sabharwal 2310.07923); compute-optimal empirical policies allocate effort by problem difficulty (Snell 2408.03314); later studies report plateau and inverse scaling (2505.20522; 2507.14417).
4. **Main assumptions:** bounded transformer size in complexity analyses; empirical proposal/verifier systems and benchmark-dependent difficulty proxies in scaling work.
5. **Known boundaries:** expressivity classes and empirical compute frontiers are documented, but the retained corpus does not yield a common theorem covering generator, verifier, correlation and adaptive stopping.
6. **Theory–practice gap:** deployed systems reuse correlated samples and imperfect verifiers, unlike independent-sample or oracle-allocation abstractions.
7. **Observational indistinguishability:** a plateau can arise from proposal collapse, verifier noise, selection bias or intrinsically hard instances.
8. **Conflicting-looking predictions:** “more search helps” and inverse-scaling observations differ because the error dependence and selection mechanism differ.
9. **Missing sharp boundary (`OUR INFERENCE`):** necessary/sufficient conditions for monotone benefit versus plateau/degradation with correlated proposals and a misspecified verifier.
10. **CPU fit:** medium-high for finite decision models, concentration bounds and exact enumeration; validating LLM-scale realism is not CPU-only.
11. **2026 timeliness:** very high but moving rapidly.
12. **Collision risk:** very high; many 2025–2026 papers use different names for allocation, self-consistency, verifier selection and adaptive computation.

## F03 — Self-supervised and contrastive representation learning

1. **Phenomenon / practice motivation:** augmentations or paired views produce transferable representations without full labels.
2. **Why it matters:** representation reuse, invariance and multimodal alignment are basic ingredients of modern learning systems.
3. **Strongest explanations:** contrastive risk connects to downstream separability (Arora 1902.09229; HaoChen 2106.04156); under structured generative assumptions, learned embeddings identify latent factors or content (Zimmermann 2102.08850; von Kügelgen 2106.04619; Daunhawer 2303.09166).
4. **Main assumptions:** injective generators, known shared/private latent blocks, ideal augmentation semantics, continuous latents, sufficient negatives and population optimization.
5. **Known boundaries:** identifiability is typically only up to an equivalence class; multimodal block-identifiability is established in a paired latent model.
6. **Theory–practice gap:** actual views are stochastic, partially observed, misaligned and finite-sample; model/latent dimensions may be unknown.
7. **Observational indistinguishability:** multiple invertible or blockwise transformations yield the same contrastive objective and downstream linear performance.
8. **Conflicting-looking predictions:** alignment is often treated as beneficial, whereas Cai et al. 2504.10143 show structured misalignment can carry information.
9. **Missing sharp boundary (`OUR INFERENCE`):** quantitative near-identifiability under stochastic sharing, partial misalignment, mixed discrete/continuous factors and finite negatives.
10. **CPU fit:** high for latent-variable proofs and small synthetic identifiability diagnostics.
11. **2026 timeliness:** high; the 2026 geometric analysis and an unresolved anonymous near-identifiability submission increase both relevance and uncertainty.
12. **Collision risk:** very high across nonlinear ICA, causal representation, multiview learning and SSL terminology.

## F04 — Feature learning, kernel/mean-field and finite width

1. **Phenomenon / practice motivation:** wide networks can behave like fixed kernels or learn features; the regime changes optimization and scaling.
2. **Why it matters:** kernel approximations can mispredict representation change and generalization at practical widths.
3. **Strongest explanations:** NTK gives lazy infinite-width dynamics (Jacot 1806.07572); mean-field/transport analyses capture feature evolution (Chizat 1805.09545); parameterization dichotomies characterize infinite-width feature learning (Yang–Hu 2011.14522).
4. **Main assumptions:** asymptotic width, homogeneous/stylized models, gradient flow or specified learning-rate scaling; newer results often use MSE and structured feature spans.
5. **Known boundaries:** Woodworth 2002.09277 gives an exact lazy/rich transition in a stylized model; Bordelon 2409.17858 predicts scaling-law gains; Bassetti 2406.03260 gives exact finite-width Bayesian deep-linear effects.
6. **Theory–practice gap:** practical width, sample size, initialization scale, step size and optimizer interact simultaneously.
7. **Observational indistinguishability:** similar training loss can arise from kernel fitting or feature movement, while generalization diverges.
8. **Conflicting-looking predictions:** infinite-width dichotomies are sharp in parameterization, yet finite networks can cross regimes continuously.
9. **Missing sharp boundary (`OUR INFERENCE`):** a joint finite-width/sample/scale crossover with matched consequences for prediction, not only parameter motion.
10. **CPU fit:** high for solvable linear/two-layer models and random-matrix asymptotics.
11. **2026 timeliness:** high; current scaling-law and finite-width papers make a broad “feature learning matters” result insufficient.
12. **Collision risk:** high across mean-field, random features, Bayesian neural networks and scaling-law communities.

## F05 — Optimization dynamics, edge of stability and grokking

1. **Phenomenon / practice motivation:** training often reaches sharpness near the discrete-time stability threshold; delayed generalization can occur after interpolation.
2. **Why it matters:** these behaviors challenge monotone-loss and small-step intuitions.
3. **Strongest explanations:** progressive sharpening and edge-of-stability dynamics are documented/analyzed (2103.00065; 2207.12678; 2210.04860); phase-dependent implicit bias can induce grokking (2311.18817).
4. **Main assumptions:** quadratic/second-order or separable stylized models, full-batch GD, specific data symmetries and long training horizons.
5. **Known boundaries:** exact mechanism examples now exist, including the 2025 minimalist edge-of-stability construction.
6. **Theory–practice gap:** optimizer noise, normalization, architecture and data geometry jointly affect the dynamics.
7. **Observational indistinguishability:** delayed generalization can be attributed to representation learning, norm growth, implicit regularization or data simplicity.
8. **Conflicting-looking predictions:** local stability analysis predicts divergence beyond a threshold, while nonlinear trajectories can remain bounded near it.
9. **Missing boundary:** a transferable predictor-to-generalization consequence would be valuable, but the current formulation is too broad to admit as a gap.
10. **CPU fit:** high for dynamical systems and toy networks.
11. **2026 timeliness:** medium; crowded mechanism literature raises the bar.
12. **Collision risk:** very high. This frontier is monitored but not shortlisted.

## F06 — Deep-learning generalization, PAC-Bayes and complexity

1. **Phenomenon / practice motivation:** overparameterized models generalize despite interpolating data.
2. **Why it matters:** reliable complexity measures could connect training choices to predictive risk.
3. **Strongest explanations:** PAC-Bayes yields data/posterior-dependent certificates (1703.11008; 1707.09564; 2209.02525; 2402.13285), while Nagarajan–Kolter 1902.04742 shows limits of broad uniform-convergence explanations.
4. **Main assumptions:** chosen priors/posteriors, bounded or sub-Gaussian losses, stability/algorithmic conditions, and sometimes computable surrogate complexity.
5. **Known boundaries:** nonvacuous certificates exist in selected settings, but the numerical value and explanatory causality are distinct questions.
6. **Theory–practice gap:** optimizing a bound or measuring it after training need not explain why a particular representation generalizes.
7. **Observational indistinguishability:** many posterior/prior choices can certify the same predictor with different values.
8. **Conflicting-looking predictions:** parameter-count-independent bounds coexist with impossibility results for overly uniform frameworks.
9. **Missing boundary:** “explain deep generalization” is not sharp enough; a model/algorithm-specific contradiction would be required.
10. **CPU fit:** high for analytic bounds, but empirical certificate validation can be costly.
11. **2026 timeliness:** medium unless connected to a current training phenomenon.
12. **Collision risk:** very high; broad PAC-Bayes application is likely incremental. Not shortlisted.

## F07 — Diffusion, score models and flow matching

1. **Phenomenon / practice motivation:** learned vector/score fields generate high-dimensional data through stochastic or deterministic dynamics.
2. **Why it matters:** sample quality and cost depend on score/velocity estimation and discretization.
3. **Strongest explanations:** score-to-sampling reductions (Chen 2209.11215), nearly ambient-dimension-linear diffusion bounds (Benton 2308.03686), and unifying stochastic-interpolant/flow views (2303.08797; 2210.02747).
4. **Main assumptions:** smooth/noised distributions, access to approximate scores or velocities, regular paths, and specified discretization; manifold results impose low-dimensional support structure.
5. **Known boundaries:** Potaptchik 2410.09046 obtains sharp linear intrinsic-dimension behavior for diffusion under a manifold hypothesis; Pi et al. (ICML 2026) give near-minimax intrinsic-dimension flow rates under a linear subspace model.
6. **Theory–practice gap:** score and velocity estimation assumptions are rarely calibrated on the same function class and data geometry.
7. **Observational indistinguishability:** comparable distribution error can hide different estimation, stiffness and discretization costs.
8. **Conflicting-looking predictions:** stochastic and deterministic paths can look statistically comparable while their error propagation differs.
9. **Missing sharp boundary (`OUR INFERENCE`):** an apples-to-apples statistical/computational comparison under the same singular/low-dimensional data and learned-field error model.
10. **CPU fit:** medium-high for Gaussian mixtures, subspaces and numerical ODE/SDE checks.
11. **2026 timeliness:** high; the ICML 2026 flow result sharply reduces the available space.
12. **Collision risk:** very high across diffusion, flow, stochastic interpolants and optimal transport.

## F08 — Conformal validity, calibration and distribution shift

1. **Phenomenon / practice motivation:** prediction sets should retain coverage while remaining useful under nonexchangeable or adaptive data.
2. **Why it matters:** coverage without informativeness can be operationally empty.
3. **Strongest explanations:** adaptive/online conformal controls long-run error or local regret under shift (2106.00170; 2208.08401); weighted methods go beyond exchangeability (2202.13415); risk-control variants extend the target (2208.02814).
4. **Main assumptions:** exchangeability replacements, known/estimable weights, online feedback, or access to the joint distribution in the most general constructions.
5. **Known boundaries:** Prinster 2405.06627 establishes distribution-specific validity constructions for arbitrary joint laws, with general constructions potentially factorial and distribution-dependent.
6. **Theory–practice gap:** validity can be obtained by very large sets; feedback shift couples decisions to future data.
7. **Observational indistinguishability:** identical marginal coverage can conceal radically different conditional failures and set sizes.
8. **Conflicting-looking predictions:** arbitrary-shift long-run validity and impossibility of strong conditional validity concern different guarantees.
9. **Missing sharp boundary (`OUR INFERENCE`):** minimax informativeness/regret under adaptive feedback and partial shift structure, conditional on a specified validity target.
10. **CPU fit:** high for online proofs and adversarial enumeration.
11. **2026 timeliness:** high for safety/uncertainty, but the guarantee must be operationally meaningful.
12. **Collision risk:** high across calibration, online learning, selective prediction and robust statistics.

## F09 — Offline reinforcement learning

1. **Phenomenon / practice motivation:** learn/evaluate policies from fixed trajectories with partial state-action coverage and function approximation.
2. **Why it matters:** distribution shift and bootstrapping can produce severe extrapolation error.
3. **Strongest explanations:** pessimism controls unsupported actions (2107.06226; 2106.06926), while function approximation can create fundamental barriers (2111.10919).
4. **Main assumptions:** concentrability/coverage, realizability or Bellman completeness, linear classes, trajectory versus transition data and comparator choice.
5. **Known boundaries:** Jia 2403.17091 characterizes state aggregation/trajectory OPE using aggregated concentrability; Golowich–Moitra 2406.11686 give square-root-order inherent-Bellman-error upper/lower behavior in their policy-learning setting.
6. **Theory–practice gap:** approximate representations violate exact Bellman closure, and useful coverage may exist only relative to an optimal policy.
7. **Observational indistinguishability:** identical one-step marginals can correspond to different trajectory information and identifiability.
8. **Conflicting-looking predictions:** pessimistic upper bounds may suggest graceful approximation error while lower bounds show square-root degradation.
9. **Missing sharp boundary (`SOURCE-STATED` + `OUR INFERENCE`):** whether optimal-comparator/data geometry permits linear rather than square-root dependence on inherent Bellman error, and the matching necessity condition.
10. **CPU fit:** high for finite MDP constructions, linear algebra and exhaustive lower-bound witnesses.
11. **2026 timeliness:** high, provided the result has a clear policy-learning consequence.
12. **Collision risk:** medium-high; the formulation must separate OPE, policy optimization and online-to-offline settings.

## F10 — Synthetic data, recursive training and model collapse

1. **Phenomenon / practice motivation:** models increasingly train on outputs from earlier models, sometimes mixed with or filtered against real data.
2. **Why it matters:** recursive data pipelines can lose rare modes/tails or reinforce errors.
3. **Strongest explanations:** replacement recursion can cause distributional degradation (2305.17493; 2307.01850); tail exponents expose rare-event loss (2402.07043); regression models allow exact analysis (2402.07712).
4. **Main assumptions:** parametric estimators or idealized generators, specified replacement/mixing schedules, independent generations and often perfect knowledge of data provenance.
5. **Known boundaries:** Gerstgrasser 2404.01413 shows accumulating real data can prevent collapse in its setting; Dohmatob gives clean/synthetic mixing effects.
6. **Theory–practice gap:** actual pipelines select, deduplicate and verify synthetic samples with imperfect, adaptively trained filters.
7. **Observational indistinguishability:** central metrics can remain stable while tail mass or diversity decays.
8. **Conflicting-looking predictions:** collapse is inevitable under replacement regimes but avoidable under accumulation/mixing; the data protocol resolves the apparent contradiction.
9. **Missing sharp boundary (`OUR INFERENCE`):** long-run tail preservation under adaptive selection, imperfect verification and a finite clean-data refresh budget.
10. **CPU fit:** very high for recursive distributions, order statistics and small simulations.
11. **2026 timeliness:** high as synthetic-data use expands.
12. **Collision risk:** high; filtering, self-training, distillation and contamination use overlapping models.

## F11 — Preference learning, reward modeling and alignment

1. **Phenomenon / practice motivation:** pairwise preferences train policies directly or through reward models, often off-policy and relative to a reference.
2. **Why it matters:** preference optimization can improve chosen responses while failing to recover a stable ranking or utility.
3. **Strongest explanations:** DPO reparameterizes a regularized reward objective (2305.18290); ΨPO/IPO analyze broader preference links and misspecification (2310.12036); Chen 2405.19534 quantifies ranking failure/reference effects.
4. **Main assumptions:** Bradley–Terry-type or generalized links, stationary annotator utilities, reference support and specified sampling policies.
5. **Known boundaries:** policy-labeled preference learning (Cho 2505.06273) addresses preference-only likelihood mismatch; Lv 2506.22578 links RLHF and contrastive objectives.
6. **Theory–practice gap:** preferences are collected adaptively from changing policies and heterogeneous annotators; support can be poor.
7. **Observational indistinguishability:** the same observed pair probabilities can be explained by different utilities, links or exposure policies.
8. **Conflicting-looking predictions:** direct optimization can be policy-optimal for one regularized objective yet inconsistent for global ranking.
9. **Missing sharp boundary (`OUR INFERENCE`):** utility/ranking recovery or safe improvement under simultaneous link misspecification, policy-dependent collection and reference-support limits.
10. **CPU fit:** high for finite choice models and convex/duality analysis.
11. **2026 timeliness:** very high, but practical significance must go beyond re-deriving a loss.
12. **Collision risk:** very high across econometric choice, bandits, contrastive learning and RLHF.

## F12 — Multiview, multimodal and foundation-model representation theory

1. **Phenomenon / practice motivation:** representations combine partially overlapping modalities whose alignment and observability are imperfect.
2. **Why it matters:** modality fusion, retrieval and transfer rely on what shared structure is identifiable.
3. **Strongest explanations:** multiview nonlinear ICA supplies identifiability templates (1905.06642); partial-observability causal representation results refine them (2311.04056); multimodal contrastive block-identifiability appears in 2303.09166.
4. **Main assumptions:** conditionally independent views, invertible mixing, sufficient overlap/connectivity and known shared/private factor structure.
5. **Known boundaries:** equivalence classes and block recovery can be characterized; Cai 2504.10143 shows structured misalignment itself may identify useful cross-modal information.
6. **Theory–practice gap:** modalities can be missing not at random, temporally offset, semantically many-to-many and high-dimensional.
7. **Observational indistinguishability:** shared and modality-specific factors can rotate/mix while preserving paired-data objectives.
8. **Conflicting-looking predictions:** forcing perfect alignment can remove information that misalignment-based theory regards as useful.
9. **Missing boundary:** this overlaps G03; it is not counted as a separate gap to avoid duplicating one idea family.
10. **CPU fit:** high for latent-variable counterexamples and graph/identifiability proofs.
11. **2026 timeliness:** very high; Cai 2601.19597 adds a geometric mechanics formulation.
12. **Collision risk:** very high across causal representation, nonlinear ICA, optimal transport and contrastive geometry.

## Cross-frontier judgment

- The most crowded frontiers are test-time compute, representation identifiability, diffusion/flow comparison and preference learning. Their high relevance does not offset unresolved formulation collisions.
- Offline RL and adaptive conformal prediction currently provide the sharpest source-anchored open boundaries, but still require current forward-citation audits before Idea Generation.
- Broad deep-generalization, generic grokking and generic feature-learning claims are too underspecified for the next round.
- Multimodal foundations and SSL are merged into one gap family because their mathematical collision surface is shared; counting them separately would overstate breadth.

## Phase 1R2.5 formulation-level collision outcome

The second mapping cycle's three provisional records received the common
field-level dictionary, primary-full-text audit, exact reduction/algebra check
and paper-floor red team.  Their terminal states are:

- `R2-G01`: `DEMOTE-NOT-THEORY` — the stable object is a released-model causal
  interpretability audit; router summaries do not identify coalition-aware
  functional response without a new testable structural assumption.
- `R2-G02`: `CLOSED/KILL` — unrestricted minimal trace is the deletion-answer
  quotient; central/ticketed memory, mergeable statistics, checkpointing and
  stochastic replay are already distinct concrete access models.
- `R2-G03`: `CLOSED/KILL` — matched exposure leaves a standard affine
  ordered-product/commutator object, with the ML-specific finite-epoch context
  already covered by reshuffling theory.

This update authorizes no Idea Generation.  The only recommended research-state
transition is to terminate these IDs and begin a new, failure-informed Phase
1R3 frontier map after PI approval.

## Phase 1R3 source-anchored theorem-seam outcome

Phase 1R3 changed the discovery unit from a topical gap to a source-pair tuple:
verified phenomenon, comparable theorem/limit anchors, one precise distinction,
a native information interface and a finite falsifier.  The G1--G10 protocol
was frozen before Round 3 observation under SHA-256
`10B3678055AB1B7092C168113174CD4012A3ABDACD6EF625EF442AB8EFB921ED`.

Twelve fronts received primary theorem-locus and current-neighbor inspection:
retrieval-augmented learning; model merging; weak-to-strong learning;
performative prediction; Byzantine/distributed learning; active/selective
feedback; watermarking/provenance; adaptive evaluation/contamination;
tool-using agents; multi-agent/self-play; state-space models; and causal/
invariant learning.  Five strongest source-pair hypotheses received complete
27-field records (`R3-S01`--`R3-S05`), but none is admitted as a theorem seam:

- `R3-S01` joined learned-retriever excess risk to a fixed-predictor Gaussian
  noisy-context model; it failed common quantifiers, native observability and
  the single-breakthrough gate.
- `R3-S02` sought one gold-free weak-to-strong condition across expansion,
  random-feature and linear-logistic theories; the regimes are not comparable,
  the obvious conditions are latent, and the submodels already have direct
  boundaries.
- `R3-S03` sought a public, robust and unforgeable watermark boundary, but
  secret/public key games, symbolic/semantic edits and quality-oracle attacks do
  not share one access model; coding and cryptographic axes are densely
  occupied.
- `R3-S04` sought dynamic performative regret under an unknown endogenous/
  exogenous decomposition; the comparator and mixture components are not
  learner-observable, while static/history rates already have matching results.
- `R3-S05` sought a code-checkable memory-decay characterization for last-
  iterate self-play; A2L reifies the running average, OFTRL negatives concern a
  different update class, and a universal code property plus convergence
  characterization is a double bridge.

Seven other fronts were closed before seam-card status.  Model merging lacked a
weight-only risk identifier; Byzantine learning already had matching rates,
breakdown and poisoning bridges; strategic active learning lacked a verified
human phenomenon and collided with decision-tree theory; adaptive reuse and
contamination used incompatible causal/access models; tool-agent verification
proved only supplied specifications; SSM expressivity did not imply training or
length generalization and its representation cells were occupied; causal/
invariant positives used latent/grouping information absent from native access.

The cross-front failure is structural: connecting the timely phenomenon to the
theorem anchor repeatedly requires one new identifiability/representation result
and a second learning, optimization or security result.  Round 3 therefore has
an empty formulation-audit set and ends in
`RETURN TO RESEARCH-STRATEGY REDESIGN`.  No Idea Generation, proof, experiment,
ranking or paper work is authorized.  The redesign should begin from pairs of
theorem loci already sharing the same encoded input, access and guarantee,
rather than another broad topic list.

## Phase 1R4A — native-object intake and kernel-eligibility screen

Round 4 restricted intake to three native-object clusters and screened no more
than two objects per cluster.  The exact source and query trail is in
`literature/round4/`; this section records only the global outcome.

### A. Adaptive optimizer state dynamics

The cluster is dense but one exact object remains qualified for a bounded proof
kernel: whether state-only rounding of AdamW's persistent second-moment buffer
has an iteration-level logarithmic mantissa necessity on one fixed,
constant-dimensional cyclic least-squares instance.  Tang--Li--Zou give
sufficient convergence scalings under floating-point errors; Gupta et al. give
a one-step AdamW update-distortion lower result; Mayekar--Tyagi and Kim give
bit-constrained stochastic-oracle lower bounds.  None of the inspected results
shares all seven frozen fields: explicit finite-sum input, exact access except
for stored `v_t`, fixed binary mantissa recursion, fixed-dimensional existential
family, long-horizon stationarity target, necessity guarantee and constant-size
finite object.  This is a qualified noncollision in a dense neighborhood, not
evidence that the separating statement is true.

The second adaptive-optimizer card was closed.  The full-batch versus
per-sample Adam margin-geometry question is already answered by the NeurIPS 2024
full-batch analysis and the ICLR 2026 per-sample analysis.

### B. GNN oversquashing and structural bottlenecks

Both admitted formulations were closed at the exact-object screen.  Chen et
al.'s ICLR 2026 graph family directly shows severe Jacobian attenuation while
multiple discrete curvatures remain positive, closing curvature necessity.
Black et al.'s ICML 2023 effective-resistance bounds directly cover the proposed
pairwise/global Jacobian-control object.  Di Giovanni et al.'s width--depth--
topology analysis and Kemper et al.'s message-passing complexity further make a
renamed generic propagation proxy ineligible.

### C. Neural-operator discretization boundaries

Both admitted formulations were closed.  ReNO already formalizes operator
aliasing and representation equivalence across discrete representations;
Furuya et al. give a no-go/positive continuous-discretization boundary, and Gao
et al. analyze discretization mismatch.  For the Fourier-linear statistical
object, Subedi--Tewari already separate and upper/lower control statistical,
grid and truncation errors.  Lanthaler--Stuart--Trautner and Reinhardt--Wang--
Zech supply adjacent forward-discretization and statistical-learning results.

### Portfolio consequence

Six objects were screened: one is `KERNEL-ELIGIBLE` (`R4-O01`) and five are
`CLOSE AT SCREEN`.  The proposed bounded portfolio is exactly `{R4-O01}`;
unused capacity is not filled.  No proof kernel, enumerator, proof, experiment,
ranking or Idea Generation is authorized.  A future exact-kernel `SIGNAL` would
still require the separately approved S1 vertical theorem-lineage audit before
any Idea Generation decision.

## Phase 1R5A — decisive-kernel intake

Round 5 added a hard pre-execution terminability gate after R4-O01 demonstrated
that a finite alphabet and coherent quantifiers need not make either proof
branch bounded.  Intake was restricted to three clusters and two objects per
cluster.  The exact query and theorem loci are recorded in
`literature/round5/`.

### A. Exact and stagewise data attribution

The exact ridge leave-one-out versus influence ranking fork is completely
finite, but PRESS/Sherman--Morrison already supplies the deletion formula; the
remaining weak-order comparison is standard arithmetic below the theoretical-
ML floor.  The finite linear-SGD order-invariance fork is also decidable, but
its affine adjacent-swap commutator reopens the historical R2-G03 object.
Current trajectory-attribution work by Lee et al., Shi et al. and Deng et al.
further occupies the generic stage/recurrence/error framing.

### B. Truncated support and finite automata

With known PDFA states, top-`p` support identifiability under interval
probabilities reduces completely to rational ordering/cumulative-threshold LP
cells; with hidden states, a separate representation theorem is required.
Thus the object is either standard mathematics or nonterminable.  The second
object is directly occupied: Bhattamishra--Blunsom--Kanade's padded ADFA
construction transfers conventional PAC hardness to the positive-example NSP
setting, while Angluin and weighted-automata work describe richer query cells.

### C. Bilevel and truncated hypergradients

For a fixed quadratic, the exact descent question for a truncated
hypergradient is the sign of one finite matrix inner product.  Shaban et al.
already give truncation error, sufficient descent, convergence and failure
results; Grazzi et al. give contraction-based iteration complexity.  The
residual fixed-instance sign is standard mathematics.  The LLUC
differentiability candidate is an exact collision with Wu et al. Lemma B.6 and
Theorem 4.1; Chen--Xu--Zhang provide the neighboring general-convex hardness.

### Portfolio consequence

Six cards were screened and all six closed at intake: three as standard
mathematics, two by direct collision and one as a historical reopening.  No
Object Card is `OBJECT-VALID`, no candidate specification exists, no kernel was
executed and the proposed portfolio is empty.  The Round-5 recommendation is
`NO DECISIVE KERNEL — RETURN TO OBJECT INTAKE`, subject to a separate PI
decision.

## Phase 2R6 — reverse-theorem synthesis outcome

Phase 2R6 changed the discovery unit from a bounded local object to a conjectural
paper-level Program with one central bridge and a decision-changing kernel.
Fourteen source-supported tensions were extracted after a frozen protocol; ten
became raw program sketches.  Nine were killed without replacement by direct
2025--2026 collision, standard/nondecisive kernels, independent second
breakthroughs or historical reopening.

One unranked Program survives generation: `R6-P01`, a Type B/D boundary for when
an optimizer changes a neural learning-curve exponent rather than only a
prefactor or finite crossover.  The live 2026 tension is precise:
Ramani--Jain report optimizer-dependent fitted exponents in a random-feature
model and mark their proposition informal, whereas Volkova et al. stabilize
optimizer scaling fits through shared exponents and prove spectral phases only
for GD on a fixed quadratic.  Bahri, Maloney and Bordelon supply the backward
spectral/random-feature lineage.  No inspected primary theorem combines a
sample-dependent preconditioner, label-weighted effective spectral tail,
matching exponent/prefactor regimes and a native-data consistency result.

This is not novelty evidence.  Collision risk is medium-high because the
Program can degenerate into rigorous completion of a current workshop paper or
a routine deterministic-equivalent corollary.  Its noncommuting two-block
kernel is designed precisely to decide that issue, but was not run.  The
Program is `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`, unselected and not
authorized for proof or kernel execution.

Round-6 source additions include arXiv:2605.29387, arXiv:2602.07712,
arXiv:2606.13732, ICLR-2024 active TTA, NeurIPS-2025 TTA monitoring,
arXiv:2512.21288, arXiv:2603.05204 and the scaling/random-feature ancestors.
The authoritative current screen is in `literature/round6/`.

## Phase 3R6 — R6-P01 dedicated Tournament closure

The dedicated vertical audit corrected the generated controlling statistic and
substantially narrowed the literature residual.  The dimensionally valid native
training statistic is the normalized left-singular response measure; a
noncommuting population test risk instead requires a source/test-weighted
bilinear spectral object.  Consequently, the generated two-term risk formula is
not an identity and optimizer comparisons must separate width, joint
width--time, fixed-width time, charged compute and fitted-window slopes.

The current theorem lineage is denser than the Phase 2R6 preliminary screen:

- Bach (2025), Velikanov--Yarotsky (JMLR 2024), Kunstner--Bach (NeurIPS 2025)
  and Volkova et al. (2026) make scalar weighted-spectral/Tauberian optimization
  powers standard;
- Amari et al. (ICLR 2021; preprint 2020) and Yang (2024) already establish preconditioner-dependent
  generalization/rate changes in adjacent linear/RKHS/nonparametric settings;
- Defilippis--Loureiro--Misiakiewicz (NeurIPS 2024),
  Latourelle-Vigeant--Paquette, Atanasov--Zavatone-Veth--Pehlevan, and
  Bordelon--Pehlevan provide random-feature risk, scaling, dynamics and
  deterministic-equivalent ancestors;
- Knowles--Yin and Fan--Ma--Paquette--Wang (2026) make anisotropic bilinear
  resolvent control an existing method family;
- Misiakiewicz--Saeed estimate a KRR risk curve by GCV, but do not identify the
  proposed bimeasure tail or optimizer exponent.

No direct theorem or certified routine composition was found for the only
remaining bridge: uniform source/test-bimeasure control for a growing empirical
spectral filter at a regular-varying hard edge.  This is a collision-screen
result, not novelty credit.

R6-P01 nevertheless closes at Gate 2.  Its literal fixed two-block K2 has a
genuine nonzero commutator but no regular-varying population/source tail.  A
critical sample-covariance hard edge has a fixed universality exponent, and the
nominal `lambda^{-q}` optimizer pair mechanically injects the transformed edge.
Adding power tails inside the blocks turns K2 into the full unbounded central
theorem.  The Program is therefore `KILL R6-P01 — KERNEL NOT REPRESENTATIVE`.
The detailed search, field comparison and composition audit are in
`literature/round6/tournament/`; no novelty claim is authorized.

## Phase 1R7 — fresh frontier remapping

Round 7 replaced Program generation with an object-first frontier map. It
covered fourteen distinct domains and the requested current theory venues,
then applied historical distinctness, source tension, exact native object,
paper-shaped residual, representative mechanism, one bridge, composition
collision and five-reviewer paper-floor gates in that order.

Twelve records closed at their first fatal gate. The most important negative
findings are interface rather than search failures: guided generation and
test-time compute comparisons changed information models; an ideal selective-
shift quantity was not native-observable; an information-allocation phase
transition omitted representation and optimization; a DP class-existence open
problem lacked a bidirectionally representative local family. The block-MAC-
Bayes and graph-positional-encoding targets had direct primary collisions.

Two unranked gaps survive mapping:

- `R7-G01`: central exact learning--unlearning memory. COLT-2025 proves an
  eluder-dimension central lower, supplies a ticketed star-number upper and
  explicitly leaves an eluder-controlled central upper open. The representative
  object is a dimension-growing concept--point incidence/version-space system
  with the same centralized state and arbitrary deletion interface.
- `R7-G02`: unknown-marginal sequential abstention under adaptive clean-label
  injections. COLT-2026 covers all finite-VC classes against oblivious
  injections and structured classes against adaptive injections; arXiv
  2602.20111 adds a VC-one square-root lower and certificate-based structured
  uppers but does not close the all-finite-VC adaptive cell. The representative
  object retains the full adaptive concept-class tree and native feedback.

For both records the collision conclusion is only
`NO DIRECT COLLISION LOCATED — ZERO NOVELTY CREDIT`. The former remains exposed
to dynamic-compression/data-structure composition; the latter to equivalence
with very recent certificate-dimension theory. They are synthesis inputs only,
not Programs, candidate theorems, selected Ideas or authorization to proceed.
The authoritative Round-7 literature evidence is in `literature/round7/`.

## Phase 2R7 — source repair and deep lineage closure

The competitive synthesis re-read the decision-critical full versions and
corrected two mapping-level overstatements before branch generation.

For central learning--unlearning, the source's general object is randomized
`(epsilon,delta)` output-distribution comparison. The unique exact Round-7
restriction is `(0,0)` equality with the retraining output law, not deterministic
correctness. `Unlearn` receives the complete deleted tuples, storage is
worst-case auxiliary bits, Theorem 4.3 states `Omega(min{n,e(H)})`, and Theorem
D.3 derives `s(e(H)+2m(H)+1)`-bit version-space compression only from an exact
central scheme. Appendix G transfers lower-bound instances to ERM and gives
ticketed realizable-data constructions; it is not a routine central upper lift.

The G01 lineage includes ordinary and version-space compression, teaching/
identification, ticketed mergeability, bounded-deletion summaries, one-way
communication, and turnstile/dynamic rank. No direct theorem answering the
central open question was verified, but the three generated formulations failed:
the upper had no decisive negative kernel, the parity separation needed a second
positive theorem, and the exact answer-table characterization was circular.

For adaptive distribution-free abstention, Yu--Blanchard v2 and the COLT-2026
record give all-finite-VC oblivious guarantees and adaptive guarantees under
finite reduction dimension; their full theorem already covers finite-dimensional
linear classifiers. Edelman--Goel v1 gives the VC-one square-root lower and
sufficient resilient/inference/certificate mechanisms, while explicitly leaving
a characterizing dimension open. None of these notions is verified necessary.
Smoothed adaptive-to-oblivious reductions use density-bounded distributions and
do not routinely transfer to hidden iid rounds mixed with unlimited injected
atoms.

No all-finite-VC adaptive upper, fixed finite-VC linear-hard class, or necessary-
sufficient native characterization was found; this remains zero novelty credit.
The merged G02 restriction-tree fork nevertheless failed because its claimed
kernel required both a completeness/extraction theorem and a separate VC-bound
or hard-tree-to-error theorem. Detailed evidence is in
`literature/round7/synthesis/`.
