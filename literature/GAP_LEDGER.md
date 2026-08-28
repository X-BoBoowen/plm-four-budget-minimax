# Gap Ledger

> **Phase 1.6 terminal superseding disposition (2026-08-08):** the round-one opportunity scores below are historical evidence only. Current board: G01 `DEMOTE`; G02, G03, G04, G05, G06, G08 and G09 `CLOSED/KILL`; G07 `SURVIVE-TO-IDEA-GENERATION`. There is one survivor and no unresolved hold. See `COLLISION_AUDIT.md` and `audits/G07*.md`.

Updated 2026-08-08. The nine records below are **investigation targets for a later round**, not selected research ideas, not claims about bibliographic absence, and not proposed theorems. Each record includes active counterevidence. `SOURCE-STATED` and `OUR INFERENCE` are deliberately separated.

## Scoring convention

Scores are 1 (unfavorable) to 5 (favorable): **R** ICLR relevance; **M** ML importance; **E** evidence that a precise gap remains; **S** potential for a sharp/surprising result; **C** potential ML consequence; **A** assumption realism; **T** theoretical tractability; **V** CPU-only validation; **P** collision safety (inverse of collision risk); **I** low risk of producing only an incremental upper bound. Scores order further investigation only.

---

## G01 — Learned in-context algorithm switching under task-prior shift

- **Phase 1.5 disposition:** `DEMOTE` (medium-high); plausibly open but incremental/crowded after trained-prior, selector and OOD-task collisions.

- **领域：** Transformer / in-context learning / meta-learning.
- **核心 ML 现象：** the same trained model appears to choose different estimators from prompt evidence.
- **精确缺口：** characterize when finite-capacity gradient-based meta-training learns a decision rule that switches among in-context estimators and remains risk-competitive when the test task prior or task-family mixture differs from meta-training. The target is trained selection and robustness, not existence of transformer weights that implement candidate algorithms.
- **为什么对 ICLR 重要：** it connects a foundation-model behavior to robustness and meta-training design rather than architecture-only capability.
- **当前理论能解释什么：** constructed transformers implement regression algorithms and validation/test-based selection (Akyürek; Bai); universal approximation covers broad ICL maps (Li); specified meta-training learns a cross-task prior/regularization (Lu); recent Bayesian-mixture analysis decomposes finite-sample risk (Wakayama–Suzuki submission).
- **当前理论不能解释什么：** these results do not jointly characterize optimization-selected switching, finite capacity, and train/test prior shift in one comparable model. This is `OUR INFERENCE`, not an absence claim.
- **缺口类型：** missing characterization; assumptions gap; conflicting prediction.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Bai 2306.04637 is an explicit constructive selector, which separates implementability from learnability. (2) `VERIFIED RESULT`: Li 2506.05200 is existential approximation under regularity/covering assumptions. (3) `VERIFIED RESULT`: Lu 2505.12138 learns priors in a specified matched regime, making distribution-shift robustness a distinct condition.
- **可能否定该缺口的证据：** Bai already covers nontrivial algorithm selection; Wakayama–Suzuki treats heterogeneous task mixtures and a Bayes-optimal meta-algorithm; Shen et al. 2026 adds nonlinear manifold regression. A broader reading could show that a modest reformulation is already covered.
- **3–6 篇最接近工作及具体关系：** Akyürek 2211.15661—algorithm implementations and learned linear behavior; Bai 2306.04637—direct constructive selection counterexample to a broad gap; Li 2506.05200—capability envelope; Lu 2505.12138—trained prior/regularization; Wakayama–Suzuki 2026—finite-sample mixture/Bayes decomposition; Shen et al. 2026—nonlinear geometric task family.
- **不同 formulation 碰撞风险：** very high across meta-learning, empirical Bayes, mixture-of-tasks, model selection and OOD generalization.
- **可能产生的理论洞见类型：** necessary/sufficient stability boundary or impossibility under indistinguishable task priors; no theorem statement is proposed here.
- **无需大规模计算的可行性：** high for linear/Gaussian task mixtures, exact risk calculations and CPU enumeration.
- **最可能的 reviewer objection：** “This is a reparameterization of Bayesian meta-learning or domain shift, and the stylized model does not inform real transformers.”
- **当前证据置信度：** medium (precise delta plausible; latest-work collision high).
- **仍需完成的查新：** full forward/backward citation audit of 2025–2026 trained-ICL, OOD meta-learning and Bayesian-mixture papers; compare definitions of task shift and risk comparator.
- **机会评分：** R5 M5 E3 S4 C4 A3 T4 V5 P1 I3. **依据：** strong relevance/tractability, but collision safety is poor and a linear-task result could be judged incremental.

---

## G02 — Monotonic benefit versus plateau/degradation in test-time compute

- **Phase 1.5 disposition:** `CLOSED/KILL` (high); ICLR 2026 Best-of-Majority gives the direct non-monotone/minimax boundary.

- **领域：** LLM reasoning / adaptive computation / selection with verifiers.
- **核心 ML 现象：** increasing inference computation sometimes improves accuracy, sometimes plateaus, and sometimes reduces it.
- **精确缺口：** under a common stochastic model of correlated proposal generation, imperfect/misspecified verification and adaptive stopping, determine the boundary separating monotone expected improvement from plateau or degradation.
- **为什么对 ICLR 重要：** test-time scaling is a major deployment axis; a boundary can alter allocation and verifier design.
- **当前理论能解释什么：** chain-of-thought changes expressivity capacity (Merrill–Sabharwal); compute can be allocated using empirical difficulty-response curves (Snell); recurrent/latent depth supplies a mechanism (Geiping).
- **当前理论不能解释什么：** no retained theorem simultaneously models correlation, verifier error and selection-induced bias; this statement is `OUR INFERENCE` over the checked corpus.
- **缺口类型：** missing characterization; conflicting prediction; other—adaptive selection bias.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Wang 2505.20522 reports scaling plateaus. (2) `VERIFIED RESULT`: Gema 2507.14417 reports inverse-scaling regimes. (3) Snell 2408.03314 uses difficulty-dependent/oracle-style allocation, exposing dependence on information unavailable to a deployed allocator.
- **可能否定该缺口的证据：** Snell already gives effective compute-optimal policies empirically; a sufficiently general best-of-$n$/verifier theorem in decision theory or selective classification may subsume the proposed model.
- **3–6 篇最接近工作及具体关系：** Merrill 2310.07923—expressivity, not allocation; Snell 2408.03314—positive empirical allocation frontier; Geiping 2502.05171—recurrent depth mechanism; Wang 2505.20522—plateau evidence; Gema 2507.14417—degradation evidence.
- **不同 formulation 碰撞风险：** very high across self-consistency, search, verifier reranking, adaptive sampling, cascades and bandit allocation.
- **可能产生的理论洞见类型：** a phase diagram or impossibility/necessary condition for monotonicity.
- **无需大规模计算的可行性：** medium-high for analytic finite-output models and exact enumeration; external validity to LLMs cannot be established with CPU toys alone.
- **最可能的 reviewer objection：** “The generator–verifier model is chosen to manufacture inverse scaling and lacks measurable correspondence to deployed systems.”
- **当前证据置信度：** medium-low (phenomenon strong; formulation collision unresolved).
- **仍需完成的查新：** search operations research, selective prediction, noisy ranking and adaptive multiple testing; inspect 2026 test-time-scaling proceedings, not only ML terminology.
- **机会评分：** R5 M5 E3 S5 C5 A2 T3 V4 P1 I4. **依据：** potential consequence and phase-boundary value are high, but realism and collision safety are weak.

---

## G03 — Stable multimodal/contrastive identifiability with imperfect views

- **Phase 1.5 disposition:** `CLOSED/KILL` (high); finite-sample, misalignment and near-identifiability components are already theorem-covered.

- **领域：** self-supervised, contrastive, multiview and multimodal representation learning.
- **核心 ML 现象：** independently trained models align partly with each other and with latent factors even when views are noisy or misaligned.
- **精确缺口：** quantify near-identifiability and its error rate when shared factors are stochastic/partial, pairs are misaligned, latents mix discrete and continuous components, and negatives/samples are finite; state the recoverable equivalence class.
- **为什么对 ICLR 重要：** it would connect representation stability and multimodal alignment to testable assumptions rather than ideal paired views.
- **当前理论能解释什么：** exact latent recovery under strong generative assumptions (Zimmermann); content/style isolation under augmentation models (von Kügelgen); block-identifiability with shared/private multimodal factors (Daunhawer); information in structured misalignment (Cai 2504.10143).
- **当前理论不能解释什么：** the joint imperfect-view regime and a quantitative finite-sample stability boundary are not covered by the checked accepted sources. This is `OUR INFERENCE`.
- **缺口类型：** assumptions gap; missing characterization; theory–practice gap.
- **支持缺口存在的证据：** (1) `SOURCE-STATED`: Daunhawer discusses stochastic sharing, unknown dimensions and continuous-latent restrictions. (2) `VERIFIED RESULT`: Zimmermann requires a highly structured injective/spherical generative setting. (3) `VERIFIED RESULT`: Cai shows misalignment may be informative, so simply treating it as noise is inadequate.
- **可能否定该缺口的证据：** an anonymous ICLR 2026 manuscript already introduces statistical/structural near-identifiability for broad SSL models; Cai 2601.19597 supplies a 2026 geometric mechanics formulation. Until the anonymous record is resolved, collision cannot be bounded confidently.
- **3–6 篇最接近工作及具体关系：** Zimmermann 2102.08850—exact unimodal identifiability; von Kügelgen 2106.04619—augmentation semantics; Daunhawer 2303.09166—block-identifiability and explicit limitations; Gresele 1905.06642—multiview nonlinear-ICA collision; Yao 2311.04056—partial-observability causal views; Cai 2504.10143—misalignment as signal.
- **不同 formulation 碰撞风险：** very high across nonlinear ICA, causal representation, matrix synchronization, multiview learning and SSL.
- **可能产生的理论洞见类型：** perturbation-stable equivalence-class characterization or lower bound showing when shared structure is unrecoverable.
- **无需大规模计算的可行性：** high for latent-variable analysis and small synthetic diagnostics.
- **最可能的 reviewer objection：** “The identifiability assumptions encode the desired factors, and near-identifiability is only a continuity lemma.”
- **当前证据置信度：** medium-low because a 2026 near-identifiability collision is unresolved.
- **仍需完成的查新：** resolve the anonymous submission’s author/status; search nonlinear-ICA perturbation bounds, missing-not-at-random multiview learning and finite-negative theory.
- **机会评分：** R5 M5 E2 S4 C4 A3 T3 V5 P1 I3. **依据：** high relevance and CPU fit, but real-gap evidence and collision safety are currently insufficient.

---

## G04 — Joint finite-width crossover from kernels to feature learning

- **Phase 1.5 disposition:** `CLOSED/KILL` (high); joint width--sample--step/test-risk results now exist for quadratic networks.

- **领域：** neural-network scaling limits / optimization / generalization.
- **核心 ML 现象：** finite networks transition continuously between fixed-feature/kernel behavior and learned representations.
- **精确缺口：** identify a joint scaling boundary in width, sample size, initialization/parameterization and step size that is necessary and sufficient for non-negligible feature learning, together with a matched consequence for test prediction/generalization.
- **为什么对 ICLR 重要：** it could tell when infinite-width approximations fail for a practically meaningful metric.
- **当前理论能解释什么：** NTK/lazy dynamics; mean-field feature evolution; infinite-width parameterization dichotomy; stylized lazy/rich transitions; exact finite-width Bayesian deep-linear effects; scaling-law changes from learned features.
- **当前理论不能解释什么：** these regimes use different models and metrics, so they do not yet give a shared finite-width boundary with predictive consequences. `OUR INFERENCE`.
- **缺口类型：** missing characterization; unexplained phase transition; assumptions gap.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Yang–Hu’s dichotomy is infinite-width and parameterization-based. (2) `VERIFIED RESULT`: Woodworth’s exact transition is stylized. (3) `SOURCE-STATED`: Bordelon lists finite-width discrepancies and restricted loss/feature-span assumptions.
- **可能否定该缺口的证据：** Bassetti already gives exact finite-width feature learning in Bayesian deep-linear networks, and recent scaling-law work may contain the needed joint width/data threshold under another name.
- **3–6 篇最接近工作及具体关系：** Jacot 1806.07572—lazy reference limit; Chizat 1812.07956—lazy-training scale; Woodworth 2002.09277—exact stylized crossover; Yang–Hu 2011.14522—infinite-width dichotomy; Bordelon 2409.17858—feature-learning scaling consequence; Bassetti 2406.03260—finite-width exact solvable case.
- **不同 formulation 碰撞风险：** high across random matrices, mean-field PDEs, Bayesian neural networks and neural scaling laws.
- **可能产生的理论洞见类型：** necessary/sufficient crossover scale or noncommuting-limits result.
- **无需大规模计算的可行性：** high for solvable models and modest CPU Monte Carlo.
- **最可能的 reviewer objection：** “The boundary is specific to a toy model or merely interpolates two established asymptotics.”
- **当前证据置信度：** low-medium.
- **仍需完成的查新：** full-text audit of 2025–2026 joint width–data scaling papers and finite-width mean-field corrections; compare observables used to define feature learning.
- **机会评分：** R4 M5 E3 S5 C4 A2 T3 V5 P2 I3. **依据：** strong phase-boundary potential, but assumption realism and incremental-asymptotic risk remain problematic.

---

## G05 — Comparable diffusion-versus-flow limits on singular data

- **Phase 1.5 disposition:** `CLOSED/KILL` (medium-high); common-interpolant equivalence plus sharp branch results leave only normalization.

- **领域：** diffusion / score models / flow matching / stochastic interpolants.
- **核心 ML 现象：** stochastic and deterministic generative dynamics both exploit low-dimensional data, yet practical estimation/discretization costs differ.
- **精确缺口：** under the same low-dimensional or singular target class, function-approximation budget and learned score/velocity error criterion, characterize when diffusion versus flow has smaller end-to-end sample-plus-computation error.
- **为什么对 ICLR 重要：** it asks for a model-selection consequence, not another isolated convergence bound.
- **当前理论能解释什么：** score error can control sampling error (Chen); diffusion can have nearly $d$-linear ambient bounds (Benton) and sharp intrinsic-dimension dependence on manifolds (Potaptchik); stochastic interpolants unify dynamics; flow matching has end-to-end intrinsic-dimension rates in a linear-subspace model (Pi et al. 2026).
- **当前理论不能解释什么：** bounds use different target classes, field norms, architectures and time/discretization assumptions, preventing direct comparison. `OUR INFERENCE`.
- **缺口类型：** missing characterization; assumptions gap; theory–practice gap.
- **支持缺口存在的证据：** (1) Chen’s score-to-sampling reduction assumes an accuracy notion not directly matched to a flow velocity estimator. (2) Potaptchik and Pi both exploit low-dimensional structure but under different models and algorithms. (3) Benton’s minimal-assumption ambient bound and manifold bounds optimize different regimes.
- **可能否定该缺口的证据：** Pi et al. 2026 already obtains near-minimax flow rates; stochastic-interpolant analyses may translate score and velocity errors, making the remaining comparison a bookkeeping exercise.
- **3–6 篇最接近工作及具体关系：** Chen 2209.11215—score-to-sampling reduction; Benton 2308.03686—strong diffusion baseline; Albergo 2303.08797—common interpolation language; Lipman 2210.02747—flow objective; Potaptchik 2410.09046—sharp manifold diffusion; Pi et al. 2026—manifold flow collision.
- **不同 formulation 碰撞风险：** very high across optimal transport, SDE numerics, nonparametric estimation and generative-model theory.
- **可能产生的理论洞见类型：** separation/equivalence theorem or regime-dependent minimax phase diagram.
- **无需大规模计算的可行性：** medium-high for analytic subspace/mixture models and controlled CPU solvers.
- **最可能的 reviewer objection：** “The comparison is unfair because the two methods receive different oracle information, or tautological once norms are matched.”
- **当前证据置信度：** low-medium after the ICML 2026 collision.
- **仍需完成的查新：** inspect 2025–2026 minimax flow/diffusion equivalence and numerical-complexity papers; normalize all rates by data class, estimator class and error metric.
- **机会评分：** R5 M5 E2 S5 C5 A3 T2 V4 P1 I4. **依据：** a real separation could matter greatly, but recent closure and technical comparison risk are severe.

---

## G06 — Validity–informativeness frontier for adaptive conformal prediction

- **Phase 1.5 disposition:** `CLOSED/KILL` (high); Phase 1 confidence retracted after four mandated full-text inspections.

- **领域：** conformal prediction / online learning / uncertainty under shift.
- **核心 ML 现象：** a method can preserve a long-run coverage target under shift while returning increasingly uninformative sets.
- **精确缺口：** for adaptive feedback shifts with a specified partial-structure budget, characterize the minimax tradeoff between a valid coverage/calibration target and cumulative set size or excess-set-size regret.
- **为什么对 ICLR 重要：** it connects formal uncertainty guarantees to the usefulness of sequential ML decisions.
- **当前理论能解释什么：** adaptive and online conformal methods control long-run errors/local regret; weighting extends beyond exchangeability; conformal risk control covers general losses; validity constructions exist for any joint law.
- **当前理论不能解释什么：** arbitrary validity alone does not give efficient/informative sets, especially when predictions alter future data. `OUR INFERENCE`.
- **缺口类型：** missing characterization; lower-bound/impossibility boundary; theory–practice gap.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Gibbs–Candès handles arbitrary distribution shifts through online calibration/local regret, not a minimax set-size characterization. (2) `SOURCE-STATED`: Prinster’s fully general construction can require $O((n+1)!)$ computation and distributional knowledge. (3) Barber’s beyond-exchangeability guarantees depend on structured departures/weights.
- **可能否定该缺口的证据：** Prinster shows validity is far more general than exchangeability; online-learning regret machinery may already yield informativeness bounds when the loss is chosen as set size.
- **3–6 篇最接近工作及具体关系：** Gibbs 2106.00170—adaptive calibration; Gibbs–Candès 2208.08401—arbitrary-shift online guarantee; Barber 2202.13415—weighted nonexchangeable coverage; Angelopoulos 2208.02814—risk-control target; Prinster 2405.06627—general existence and computational caveat.
- **不同 formulation 碰撞风险：** high across selective prediction, calibration, adversarial online learning and robust statistics.
- **可能产生的理论洞见类型：** minimax lower/upper frontier, or impossibility of simultaneous conditional usefulness and adaptive validity.
- **无需大规模计算的可行性：** very high for adversarial constructions and finite-state enumeration.
- **最可能的 reviewer objection：** “Set size as loss makes this a direct online-learning reduction, or the shift budget is chosen for proof convenience.”
- **当前证据置信度：** medium.
- **仍需完成的查新：** forward citations to Gibbs/Prinster; 2025–2026 adaptive conformal, Lévy–Prokhorov/Wasserstein shift and selective-regret theory; test whether loss-vector reductions already close the tradeoff.
- **机会评分：** R4 M4 E4 S5 C4 A3 T4 V5 P2 I4. **依据：** a sharp lower/upper frontier is plausible and CPU-friendly; cross-community collision remains substantial.

---

## G07 — Optimal-comparator dependence on inherent Bellman error in offline RL

- **Phase 1.6 terminal disposition:** `SURVIVE-TO-IDEA-GENERATION`; defensible citation/formulation saturation reached, no closing theorem found, proof/value gates passed. Idea Generation has not started.

- **领域：** offline reinforcement learning with linear/value-function approximation.
- **核心 ML 现象：** small Bellman approximation error can lead to square-root rather than linear policy suboptimality.
- **精确缺口：** determine whether coverage/data geometry relative to an optimal comparator permits linear dependence on inherent Bellman error for offline policy optimization, or prove a matching impossibility under the weakest such comparator condition.
- **为什么对 ICLR 重要：** the result would distinguish when approximate representations are safe for decision making, with a direct policy consequence.
- **当前理论能解释什么：** pessimistic methods work under partial coverage/completeness; function approximation has fundamental barriers; trajectory OPE with state aggregation is characterized through aggregated concentrability; Golowich–Moitra give square-root inherent-error upper/lower behavior in their setting.
- **当前理论不能解释什么：** the optimal-comparator version highlighted in Golowich–Moitra is not resolved by their bounds or by the theorem-normalized 2024--2026 follow-ups. This combines `SOURCE-STATED`, `VERIFIED RESULT` and a qualified defensible-absence inference.
- **缺口类型：** missing characterization; lower-bound boundary; assumptions gap.
- **支持缺口存在的证据：** (1) `SOURCE-STATED`: Golowich–Moitra explicitly identify linear-versus-square-root dependence with an optimal comparator as open. (2) `VERIFIED RESULT`: their matching square-root bounds show the issue is structural, not a loose proof in that regime. (3) Foster’s barriers show why comparator/coverage assumptions cannot be omitted.
- **可能否定该缺口的证据：** Liu--Snyder--Wei 2602.12107 shows exact-$Q^\star$ hardness under optimal-policy partial coverage, while stronger-closure/model/generative results obtain linear error propagation. The terminal theorem audit verifies that none maps to the target tuple, but any future assumption-preserving theorem would close it.
- **3–6 篇最接近工作及具体关系：** Golowich–Moitra 2406.11686—direct upper/lower and source fork; Zanette et al. 2020—same IBE but online exploration; Zanette–Wainwright–Brunskill 2021—offline linear misspecification under stronger policy completeness; Munos–Szepesvári 2008—linear FVI error under generative/all-policy access; Zhou 2024—linear root error under sparse/factored structure; Liu–Snyder–Wei 2602.12107—optimal-policy partial-coverage hardness at zero approximation error, incomparable.
- **不同 formulation 碰撞风险：** medium-high across OPE, policy optimization, inherent Bellman error, Bellman completeness and concentrability definitions.
- **可能产生的理论洞见类型：** matching upper/lower condition or comparator-sensitive impossibility.
- **无需大规模计算的可行性：** very high for finite-MDP witnesses and linear algebra.
- **最可能的 reviewer objection：** “The open question is technically narrow, or the improved dependence follows from strengthening coverage until the problem becomes trivial.”
- **当前证据置信度：** high on source/proof mapping and medium-high on defensible novelty saturation.
- **仍需完成的查新：** none before the terminal decision. Future Idea Generation should monitor genuinely new post-2026 work but must not repeat this collision audit.
- **机会评分：** R4 M5 E5 S5 C5 A3 T4 V5 P3 I5. **依据：** precise evidence and upper/lower potential are strong; the main risk is narrowness or hidden equivalent formulations.

---

## G08 — Tail preservation under adaptive synthetic-data filtering

- **Phase 1.5 disposition:** `CLOSED/KILL` (high); verification and recursive-contraction theorems make the tail/adaptation residual artificial stacking.

- **领域：** synthetic data / recursive self-training / data curation.
- **核心 ML 现象：** central quality can remain stable while rare modes and tail mass deteriorate across generations.
- **精确缺口：** characterize long-run tail preservation/collapse when synthetic samples are accepted by an imperfect, adaptively updated verifier and the process receives a finite or decaying clean-data refresh.
- **为什么对 ICLR 重要：** it targets a realistic control lever—selection/verification—in foundation-model data pipelines.
- **当前理论能解释什么：** pure recursive replacement can degrade distributions; tail scaling exposes rare-event loss; real/synthetic mixing changes the outcome; accumulating real data can prevent collapse in a specified regime.
- **当前理论不能解释什么：** checked results do not jointly model adaptive verifier error, selection bias and scarce refresh. This is `OUR INFERENCE`.
- **缺口类型：** missing characterization; unexplained phase transition; theory–practice gap.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Dohmatob 2402.07043 shows tail behavior can differ from central behavior. (2) `VERIFIED RESULT`: Gerstgrasser 2404.01413 changes the conclusion by changing replacement to accumulation, proving protocol details determine the phase. (3) current models generally idealize provenance/selection compared with adaptive filtering.
- **可能否定该缺口的证据：** Gerstgrasser already provides an avoidance regime; Dohmatob analyzes clean/synthetic mixing; filtering may reduce mathematically to a state-dependent mixture kernel with standard stability conditions.
- **3–6 篇最接近工作及具体关系：** Shumailov 2305.17493—recursive replacement pathology; Alemohammad 2307.01850—self-consuming feedback; Dohmatob 2402.07043—tail exponent mechanism; Dohmatob 2402.07712—solvable regression case; Gerstgrasser 2404.01413—accumulation counterexample to inevitability.
- **不同 formulation 碰撞风险：** high across self-training, knowledge distillation, selective sampling, contamination and evolutionary dynamics.
- **可能产生的理论洞见类型：** necessary/sufficient recurrence condition, tail-index phase transition or impossibility under verifier bias.
- **无需大规模计算的可行性：** very high for one-dimensional heavy-tail models, recurrences and CPU simulation.
- **最可能的 reviewer objection：** “The verifier assumptions determine the answer, and the result is a generic Markov-chain stability fact without a distinct ML consequence.”
- **当前证据置信度：** medium.
- **仍需完成的查新：** 2025–2026 verification/selection mitigation papers, self-training theory, robust filtering and adaptive importance sampling; identify measurable verifier error parameters.
- **机会评分：** R5 M5 E3 S4 C5 A3 T4 V5 P2 I4. **依据：** practical consequence and CPU feasibility are strong; collision and assumption-selection risks are high.

---

## G09 — Preference recovery under link, policy and support misspecification

- **Phase 1.5 disposition:** `CLOSED/KILL` (medium-high); the joint triple-misspecification model is a manufactured conjunction of known pathologies.

- **领域：** preference learning / RLHF / reward modeling.
- **核心 ML 现象：** optimizing observed pairwise choices can improve a regularized policy without recovering the underlying ranking.
- **精确缺口：** characterize utility/ranking recovery or safe policy improvement when the preference link is misspecified, comparisons are collected by a changing policy, and the reference policy has incomplete support; identify which target remains identifiable.
- **为什么对 ICLR 重要：** it directly concerns what preference optimization learns and when an apparent alignment improvement is trustworthy.
- **当前理论能解释什么：** DPO’s regularized-reward reparameterization; ΨPO/IPO under broader links; ranking-error/reference effects; policy labels correcting a preference-only likelihood mismatch; connections to contrastive objectives.
- **当前理论不能解释什么：** the checked results treat important pieces, but not the simultaneous three-way regime with an explicit target hierarchy. `OUR INFERENCE`.
- **缺口类型：** missing characterization; assumptions gap; conflicting prediction.
- **支持缺口存在的证据：** (1) `VERIFIED RESULT`: Chen 2405.19534 proves preference algorithms need not learn rankings and quantifies reference dependence. (2) `VERIFIED RESULT`: Azar 2310.12036 analyzes link/objective misspecification and alternative paradigms. (3) `VERIFIED RESULT`: Cho 2505.06273 shows policy labels change identifiability/likelihood information.
- **可能否定该缺口的证据：** Cho already addresses a central mismatch; Azar’s generalized framework or contextual-dueling/bandit identifiability theory may subsume the proposed target after notation translation.
- **3–6 篇最接近工作及具体关系：** Rafailov 2305.18290—DPO baseline and reference policy; Azar 2310.12036—general link/objective theory; Chen 2405.19534—ranking inconsistency; Cho 2505.06273—policy-label remedy; Lv 2506.22578—contrastive-learning equivalence/collision.
- **不同 formulation 碰撞风险：** very high across discrete choice, learning-to-rank, dueling bandits, off-policy evaluation and contrastive learning.
- **可能产生的理论洞见类型：** identifiability hierarchy, safe-improvement impossibility or matching support condition.
- **无需大规模计算的可行性：** very high for finite-action choice models and convex analysis.
- **最可能的 reviewer objection：** “This restates classical choice-model identifiability, or policy labels trivially fix the issue by adding missing information.”
- **当前证据置信度：** medium.
- **仍需完成的查新：** search econometrics/dueling-bandit literature, 2025–2026 policy-dependent preference data and partial-support results; compare targets (utility, ranking, regularized policy value).
- **机会评分：** R5 M5 E3 S4 C5 A4 T4 V5 P1 I3. **依据：** strong relevance/realism, but cross-field collision makes a merely reformulated result likely without deeper audit.

## Comparative investigation order

Historical Phase 1 ordering is superseded. Phase 1.6 leaves G07 as the sole survivor eligible for a later controlled Idea Generation round; all other statuses remain terminal or demoted. The legacy scores are retained only as audit history.

## Negative findings and closed broad formulations

These are **not killed formal ideas**; Idea Generation has not begun.

1. **Generic ICL expressivity/capability:** deprioritized because Akyürek, Bai, Furuya and Li already provide broad constructions/approximation results; a capability-only result would have little room.
2. **Generic edge-of-stability or grokking mechanism:** deprioritized because exact stylized mechanisms and phase-dependent implicit-bias accounts already exist; no precise ML consequence was isolated.
3. **Broad PAC-Bayes explanation of deep generalization:** deprioritized as underspecified and at high risk of another framework application or vacuous/incomparable bound.
4. **Intrinsic-dimension convergence for diffusion as a standalone target:** covered substantially by Potaptchik et al. (COLT 2025), with a sharp linear dependence under its manifold assumptions.
5. **Intrinsic-dimension flow matching as a standalone target:** covered substantially by Pi et al. (ICML 2026) under a linear-subspace manifold model.
6. **“Is model collapse inevitable?” under real-data accumulation:** Gerstgrasser et al. already show the answer depends on the accumulation protocol; inevitability is not a viable broad premise.
7. **Offline OPE with state aggregation/trajectory coverage:** Jia et al. provide a sharp characterization in their setting; the retained gap is policy optimization with approximation error, not the resolved OPE question.
8. **Preference data sufficiency in the abstract:** Azar, Chen and Cho already separate objectives, ranking and policy-label information; only a carefully specified joint misspecification boundary remains discussable.
