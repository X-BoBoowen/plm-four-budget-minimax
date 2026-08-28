# Phase 1R9 Domain-Stratum Candidates

**Governing protocol:** `FRAME_DESIGN_PROTOCOL.md`, SHA-256
`9149A25F15809100CCE1A06CAB8DD6D30BB7E03F9CE74BDB49D04DCFA1FF9D40`  
**Scope:** administrative sampling strata only; no search result, source lead,
scientific claim, Object, descriptor, or downstream research artifact.

Eight genuinely distinct candidates were attempted. Eight is the frozen cap,
not a quota or survival target. The cards use only frozen history and existing
local literature to define future source-sampling interfaces.

## `R9-DC01` — Owner-side black-box canary privacy auditing

1. **Administrative candidate ID:** `R9-DC01`.
2. **Broad ML community:** privacy auditing for generative and foundation
   models.
3. **Native learner/system class:** a model owner or authorized auditor with a
   fixed black-box query budget and a prospectively specified canary protocol.
4. **Native input:** canary strings/examples fixed before training, their known
   insertion assignment, the deployed query interface, and sampled model
   responses; probability/logit access is not assumed.
5. **Output/action:** an audit decision and calibrated uncertainty statement for
   the predeclared canary experiment.
6. **Feedback/interaction:** adaptive or nonadaptive black-box query/response
   interaction under a frozen query budget; no natural-record labels are
   revealed by the model.
7. **Unavailable information:** full training corpus outside the planted
   records, weights, optimizer trajectory, natural-record membership, and a
   counterfactual retraining oracle.
8. **Target class:** error-controlled conclusions about the prospectively
   designed leakage/memorization audit, not membership claims for arbitrary
   natural records.
9. **Candidate stratum boundary:** owner-authorized planted-canary auditing with
   text-response access; it excludes external natural-record membership
   inference and white-box extraction.
10. **Why current ICLR could care—search rationale only:** deployed foundation
    models are audited through constrained interfaces, and the local 2025
    privacy-audit corpus distinguishes canary auditing, extraction, and natural
    membership claims.
11. **Theory-first suitability:** the learner, transcript, null/alternative
    design, audit action, and unavailable counterfactual are explicit.
12. **Low-compute suitability:** small discrete response models and finite query
    transcripts can represent the interface without model training.
13. **Historical eight-axis nearest families:** nearest is `R9-HX-020`
    (`P-R2-04`): natural-record membership from ordinary black-box queries,
    unavailable train/nontrain counterfactual, membership truth target,
    same-output worlds, and membership-inference theory. Here the learner is an
    authorized canary auditor; inputs include prospective insertion assignment;
    the target is a designed audit conclusion; the interaction is a bounded
    canary experiment; and natural-record truth remains expressly unavailable.
    `R9-HX-064` concerns a global DP class-existence object and has a different
    class quantifier and target.
14. **Hard-exclusion check:** no exact identity with `HX-020`; the feature that
    failed there—unobserved natural membership—is not the target here. No claim
    that ordinary black-box outputs reveal arbitrary membership is admitted.
15. **Inactive-parent/process/warning check:** no R8 inactive parent is used;
    no warning supplies credit. General privacy terminology is treated only as
    community overlap.
16. **Why not a historical reopening:** the prospective canary assignment,
    owner-side audit action, and controlled-error target materially change the
    native input, target, interaction, uncertainty, and falsifier from the
    natural-record membership lineage.
17. **Anticipated primary-source communities:** ICLR/ICML/NeurIPS privacy
    auditing, IEEE SaTML and PETS-style privacy evaluation, JMLR/TMLR learning
    theory, and arXiv versions tied to primary venue records.
18. **Risk of source scarcity:** low; the existing local ledger already records
    multiple primary audit and extraction communities, without admitting them
    as Round-9 leads.
19. **Risk of standard-mathematics manufacture:** medium; a fixed canary test
    can collapse to routine hypothesis testing unless the future source itself
    supplies an ML-native decision pressure.
20. **Risk of paper-first leakage:** medium; audit significance must not be
    inflated into a general privacy claim.
21. **Evidence confidence:** high for interface distinctness; zero credit for
    any future scientific residual.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR`.

## `R9-DC02` — Capacity-constrained token routing in sparse mixture-of-experts models

1. **Administrative candidate ID:** `R9-DC02`.
2. **Broad ML community:** sparse mixture-of-experts training and inference.
3. **Native learner/system class:** a sparse-MoE router/trainer assigning each
   minibatch's token representations to a capacity-limited expert set.
4. **Native input:** token representations, router scores, declared expert
   capacities, selected-expert outputs, labels or next-token targets during
   training, and measured routing/resource costs.
5. **Output/action:** token-to-expert assignments and router updates subject to
   declared capacity constraints.
6. **Feedback/interaction:** minibatch supervised/language-model loss together
   with capacity-overflow or measured system-cost feedback.
7. **Unavailable information:** counterfactual outputs for experts not executed,
   future token batches, latent semantic “expert identity,” and free
   all-expert ablation access.
8. **Target class:** predictive decision quality and declared capacity/resource
   compliance of the routing policy.
9. **Candidate stratum boundary:** operational token assignment under explicit
   sparse execution and feedback; it excludes post-hoc causal expert-importance
   identification.
10. **Why current ICLR could care—search rationale only:** sparse expert models
    make routing both a learning decision and a serving constraint; the local
    2025–2026 corpus records balance, specialization, misrouting, and causal
    audit formulations with nonidentical interfaces.
11. **Theory-first suitability:** action, capacity, observed loss, unexecuted
    experts, and timing are directly typed.
12. **Low-compute suitability:** finite token/expert assignment models and small
    constrained stochastic systems fit CPU or symbolic inspection.
13. **Historical eight-axis nearest families:** nearest is `R9-HX-018`
    (`R2-G01`), which asks whether router statistics predict causal expert
    importance using summaries/ablations while coalition substitutability is
    unavailable. This candidate instead gives a router an operational
    assignment action, supervised/resource feedback, and a predictive/capacity
    target; it does not output causal importance. `R9-HX-031` concerns
    Byzantine gradients/messages and honest-client identity, not token routing.
14. **Hard-exclusion check:** the nonobservable causal-importance target of
    `HX-018` is prohibited here; no proxy-sufficiency claim is imported.
15. **Inactive-parent/process/warning check:** `HX-018` is process/allocation
    only but its exact proxy lineage cannot return. No R8 parent or warning is
    used.
16. **Why not a historical reopening:** learner, action, feedback, target,
    unavailable counterfactual, and mathematical decision object are all
    operational routing quantities rather than post-hoc causal explanation.
17. **Anticipated primary-source communities:** ICLR/ICML/NeurIPS sparse-model
    learning, JMLR systems-facing learning, MLSys primary proceedings where a
    formal routing model is present, and arXiv versions of those records.
18. **Risk of source scarcity:** low to medium; many systems papers may lack a
    precise native decision formulation.
19. **Risk of standard-mathematics manufacture:** medium-high; static capacity
    assignment alone can reduce to standard matching or load balancing.
20. **Risk of paper-first leakage:** high; “specialization” narratives must not
    substitute for an observable target.
21. **Evidence confidence:** high on historical nonidentity; medium on density
    of theory-first primary sources.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR`.

## `R9-DC03` — Supervised neural algorithm execution under size extrapolation

1. **Administrative candidate ID:** `R9-DC03`.
2. **Broad ML community:** neural algorithmic reasoning and structured
   generalization.
3. **Native learner/system class:** a neural executor trained on generated or
   labeled instances of a declared algorithmic task and evaluated on larger
   instances from the same declared task family.
4. **Native input:** encoded problem instances, training answers and optionally
   declared intermediate traces, architecture, training size range, and test
   instances.
5. **Output/action:** final algorithmic answers or a declared sequence of
   intermediate predictions.
6. **Feedback/interaction:** supervised answer/trace feedback during training;
   no answer feedback during size-extrapolation evaluation.
7. **Unavailable information:** test answers, an oracle execution of the target
   algorithm at inference, latent implementation identity inside the network,
   and undeclared task-family changes.
8. **Target class:** prediction correctness or loss as instance size moves
   outside the training range for the same declared task.
9. **Candidate stratum boundary:** task-native supervised execution and
   size-split evaluation; it excludes identifying a unique hidden reasoning
   mechanism from input/output behavior.
10. **Why current ICLR could care—search rationale only:** algorithmic
    generalization is used to test structured reasoning, and the local primary
    corpus spans causal regularization, discrete executors, latent analyses,
    and evaluation critiques.
11. **Theory-first suitability:** task generator, encoded instance, supervision,
    size axis, output, and evaluation loss can be declared without a latent
    semantic label.
12. **Low-compute suitability:** finite graph/string tasks and exact small-size
    evaluation cells are available as interface microcosms, without asserting
    they represent a paper theorem.
13. **Historical eight-axis nearest families:** `R9-HX-022` asks for mechanism
    identity from behavior, with internal algorithm identity unavailable;
    `R9-HX-037` asks for a capacity-to-learnability implication from sequence
    expressivity. This candidate targets observed task loss under a declared
    train/test size split, not mechanism recovery or an expressivity proxy.
    `R9-HX-059` compares noncommon transformer architectures and is also a
    different object/access failure.
14. **Hard-exclusion check:** hidden implementation identity and generic
    expressivity-to-training inference are explicitly outside the stratum.
15. **Inactive-parent/process/warning check:** no inactive R8 parent or warning
    is invoked; the algorithmic-reasoning source community supplies sampling
    vocabulary only.
16. **Why not a historical reopening:** the observable output is task
    correctness, the feedback is supervised, the uncertainty is extrapolation
    across a declared size axis, and no latent mechanism is recovered.
17. **Anticipated primary-source communities:** ICLR/ICML/NeurIPS learning
    theory and neural algorithmic reasoning, LoG, JMLR/TMLR, and primary arXiv
    versions of current venue submissions.
18. **Risk of source scarcity:** low for phenomena, medium for theorem-locus
    sources sharing one native task interface.
19. **Risk of standard-mathematics manufacture:** medium; a fixed finite task
    can become an isolated automaton or graph calculation.
20. **Risk of paper-first leakage:** high; benchmark extrapolation alone cannot
    be treated as a scientific contribution.
21. **Evidence confidence:** high on native interface; medium on bounded
    theorem-source yield.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR`.

## `R9-DC04` — Bounded-replay continual prediction under nonstationary task streams

1. **Administrative candidate ID:** `R9-DC04`.
2. **Broad ML community:** continual learning and online nonstationary
   prediction.
3. **Native learner/system class:** an online predictor updated from a sequence
   of labeled examples while retaining at most a declared replay buffer or
   compressed state.
4. **Native input:** current example, current model/state, bounded replay
   contents, and labels revealed after prediction; task IDs are unavailable
   unless a source formulation explicitly supplies them.
5. **Output/action:** a prediction followed by a model/state and replay update.
6. **Feedback/interaction:** label-after-prediction sequential feedback under a
   potentially nonstationary task/data sequence.
7. **Unavailable information:** future task order and change points, evicted raw
   examples, counterfactual joint retraining, and latent task identity when not
   announced.
8. **Target class:** cumulative predictive loss and/or declared retained-task
   performance under the same bounded-memory interaction.
9. **Candidate stratum boundary:** approximate predictive performance under
   ongoing updates; it excludes exact deletion/retraining equivalence and
   minimum retained bits for answering deletion requests.
10. **Why current ICLR could care—search rationale only:** model updating and
    editing expose interference over time; the local corpus records both NTK
    overlap and feature-learning explanations without making them Round-9
    results.
11. **Theory-first suitability:** memory state, feedback order, unavailable
    history, and predictive loss are native and temporally explicit.
12. **Low-compute suitability:** finite task sequences and linear/two-layer
    models allow CPU-scale interface checks.
13. **Historical eight-axis nearest families:** `R9-HX-019` and
    `R9-HX-066` concern exact centralized unlearning: deletion requests,
    retraining-equivalent output laws, and worst-case retained bits.
    `R9-HX-036` concerns a code-derived memory-decay property for self-play
    last-iterate convergence. This candidate uses sequential labeled feedback,
    approximate predictive loss, bounded replay updates, no deletion action,
    and no semantic memory-property target.
14. **Hard-exclusion check:** it does not ask the deletion-answer quotient,
    exact retraining equivalence, universal minimal state, or a code-level
    convergence characterization.
15. **Inactive-parent/process/warning check:** the process-only Round-7
    unlearning parent remains inactive; no selected stratum may reuse it. This
    continual-prediction interface is recorded as materially separate, not as a
    child or repair.
16. **Why not a historical reopening:** prediction/update interaction, label
    feedback, target loss, absence of deletion requests, and absence of exact
    retraining equivalence change the core native problem on multiple axes.
17. **Anticipated primary-source communities:** ICLR/ICML/NeurIPS continual and
    online learning, AISTATS/COLT/JMLR theory, and model-editing papers only when
    they instantiate the same sequential predictive interface.
18. **Risk of source scarcity:** low to medium; native interfaces vary widely
    in task-ID and replay access.
19. **Risk of standard-mathematics manufacture:** high; simple buffer examples
    can collapse to standard online-learning regret or finite-state bookkeeping.
20. **Risk of paper-first leakage:** high; “forgetting” cannot be treated as one
    mechanism before source-level interface separation.
21. **Evidence confidence:** medium-high on historical separation; medium on
    common-interface source density.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR`.

## `R9-DC05` — Joint retriever–predictor learning under versioned datastore updates

1. **Administrative candidate ID:** `R9-DC05`.
2. **Broad ML community:** retrieval-augmented learning.
3. **Native learner/system class:** a joint retriever–predictor trained from
   query/target examples against a versioned external datastore.
4. **Native input:** training queries and targets, current datastore version,
   retrieved items/scores, and model parameters.
5. **Output/action:** retrieval subset and task prediction/answer.
6. **Feedback/interaction:** supervised task loss during training; a datastore
   version change is an exogenous update, not label feedback at deployment.
7. **Unavailable information:** future datastore contents, test targets, latent
   relevance labels for all items, and an oracle optimal retrieval count.
8. **Target class:** task prediction risk across declared datastore-version
   changes under the same joint learner.
9. **Candidate stratum boundary:** joint learning and versioned datastore
   robustness; it excludes choosing a retrieval stopping count from scores.
10. **Why current ICLR could care—search rationale only:** retrieval-augmented
    models are deployed against changing corpora, and the local theory corpus
    distinguishes joint learned-retriever risk from fixed-predictor noisy
    context models.
11. **Theory-first suitability:** datastore version, retrieval action,
    supervision, and target risk can be typed explicitly.
12. **Low-compute suitability:** finite document dictionaries and linear
    retriever/predictor models fit CPU analysis.
13. **Historical eight-axis nearest families:** `R9-HX-027` targets optimal
    retrieval count from retriever scores while relevance/noise law is hidden.
    This candidate targets supervised task risk of a joint learner under an
    exogenous datastore-version axis; it does not infer a score-only stopping
    rule. `R9-HX-034` concerns world-task certification from a supplied agent
    specification, not retrieval learning.
14. **Hard-exclusion check:** score-only sufficiency and hidden optimal-count
    targets are prohibited; nevertheless the same RAG community and learned
    retrieval component create a substantial lineage risk.
15. **Inactive-parent/process/warning check:** no R8 parent is reused. No
    process family grants an automatic reopening right.
16. **Why not a historical reopening:** feedback, output pair, target, and
    uncertainty axis differ from the stopped-score lineage, though the retriever
    interface remains adjacent.
17. **Anticipated primary-source communities:** ICML/ICLR/NeurIPS retrieval
    learning, JMLR/TMLR statistical learning, NLP venue primary work with formal
    end-to-end models, and arXiv versions.
18. **Risk of source scarcity:** medium; versioned-datastore theory may be less
    common than static retrieval experiments.
19. **Risk of standard-mathematics manufacture:** medium-high; a frozen finite
    datastore may reduce to routine robust classification.
20. **Risk of paper-first leakage:** high; “datastore drift” must not be invented
    without a source-native deployment decision.
21. **Evidence confidence:** medium on nonidentity; no credit for a scientific
    residual.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR — HIGHER HISTORICAL ADJACENCY`.

## `R9-DC06` — Bounded-state autoregressive decoding over long streams

1. **Administrative candidate ID:** `R9-DC06`.
2. **Broad ML community:** efficient long-context sequence modeling and
   autoregressive inference.
3. **Native learner/system class:** a fixed autoregressive decoder that updates
   a bounded cache/state while consuming a token stream.
4. **Native input:** model parameters, current token, retained cache/state,
   declared memory budget, and optionally a fixed compression rule.
5. **Output/action:** next-token distribution or token and the next retained
   state.
6. **Feedback/interaction:** causal token-by-token state update with no external
   label feedback during deployment.
7. **Unavailable information:** evicted activations/tokens beyond the declared
   state, future tokens, and a full-context counterfactual unless separately
   computed as an evaluation reference.
8. **Target class:** predictive fidelity/loss and declared memory/latency cost
   across stream length.
9. **Candidate stratum boundary:** sequential bounded-state decoding; it
   excludes parallel masked-token sampling and a unified diagnosis of all
   long-context degradation mechanisms.
10. **Why current ICLR could care—search rationale only:** context length and
    inference memory are deployment constraints, and local sources cover sparse
    attention, recurrent state coverage, and causal retrieval.
11. **Theory-first suitability:** state update, memory cap, causal order, output,
    and unavailable evicted history are explicit.
12. **Low-compute suitability:** finite-state linear/recurrent decoders and
    synthetic sequences fit symbolic or CPU analysis.
13. **Historical eight-axis nearest families:** `R9-HX-017` rejected a unified
    long-context degradation boundary across heterogeneous mechanisms;
    `R9-HX-025` concerns dependency/query complexity for parallel masked-token
    decoding; `R9-HX-037` concerns expressivity predicting learnability. This
    candidate fixes one causal bounded-state decoder and a fidelity/resource
    target, without mechanism identification or parallel conditional queries.
14. **Hard-exclusion check:** no common-mechanism diagnosis, dependency graph,
    or expressivity-to-training inference is admitted; historical adjacency is
    nevertheless substantial.
15. **Inactive-parent/process/warning check:** no R8 parent is used and no
    warning is converted into credit.
16. **Why not a historical reopening:** causal state update, bounded cache,
    token output, no-feedback deployment, and fidelity/resource target differ
    from all three nearest lineages.
17. **Anticipated primary-source communities:** ICLR/ICML/NeurIPS sequence
    models, JMLR/TMLR theory, MLSys inference work when it provides a formal
    learner interface, and primary arXiv versions.
18. **Risk of source scarcity:** low for methods, medium-high for primary
    theorem sources matching the exact deployment interface.
19. **Risk of standard-mathematics manufacture:** high; a fixed cache update can
    become an ordinary finite-state approximation calculation.
20. **Risk of paper-first leakage:** medium-high; memory efficiency cannot be
    promoted into a theory claim without a source-defined decision.
21. **Evidence confidence:** medium-high on interface exactness; medium on
    bounded source yield.
22. **Candidate disposition:** `DEFENSIBLE FOR FROZEN SELECTOR — HIGHER HISTORICAL ADJACENCY`.

## `R9-DC07` — Joint rank/bit/sparsity choice for parameter-efficient fine-tuning

1. **Administrative candidate ID:** `R9-DC07`.
2. **Broad ML community:** parameter-efficient fine-tuning and compression.
3. **Native learner/system class:** a fine-tuning controller choosing LoRA rank,
   precision, and sparsity for a frozen base model.
4. **Native input:** base weights, adapter factors/initialization, training data,
   declared resource budget, and local spectra/configuration summaries.
5. **Output/action:** adapter configuration and trained adapter.
6. **Feedback/interaction:** fine-tuning loss and measured resource use.
7. **Unavailable information:** future downstream labels, hardware-wide sweep,
   and population feature-learning law.
8. **Target class:** downstream utility/resource allocation.
9. **Candidate stratum boundary:** joint PEFT configuration choice.
10. **Why current ICLR could care—search rationale only:** PEFT is widely used
    and the local ledger contains rank, initialization, sparsity, and
    quantization sources.
11. **Theory-first suitability:** configuration variables are explicit, but the
    target depends on unavailable downstream utility.
12. **Low-compute suitability:** small matrix adapters are CPU-compatible.
13. **Historical eight-axis nearest families:** exact identity pressure from
    `R9-HX-021` (`P-R2-05`), which already fixes PEFT rank/bit/sparsity
    allocation from spectra/configurations with downstream labels/hardware sweep
    unavailable, and `R9-HX-055`, which closes the LoRA lazy-to-feature
    rank/scale boundary.
14. **Hard-exclusion check:** fails; the native allocation target and hidden
    downstream-utility mechanism reproduce `HX-021`, while a dynamics rewrite
    enters `HX-055`.
15. **Inactive-parent/process/warning check:** none can soften the hard exact
    identity.
16. **Why not a historical reopening:** no defensible distinction remains after
    removing configuration notation and application language.
17. **Anticipated primary-source communities:** PEFT/LoRA and compression
    sources already represented locally.
18. **Risk of source scarcity:** low.
19. **Risk of standard-mathematics manufacture:** high for finite allocation
    cells.
20. **Risk of paper-first leakage:** high.
21. **Evidence confidence:** high.
22. **Candidate disposition:** `REJECT AT GENERATION — HARD HISTORICAL IDENTITY; NO REPLACEMENT`.

## `R9-DC08` — Sparse-label safety monitoring for online test-time adaptation

1. **Administrative candidate ID:** `R9-DC08`.
2. **Broad ML community:** online test-time adaptation and monitoring.
3. **Native learner/system class:** an adapting predictor receiving an unlabeled
   deployment stream and a limited number of queried labels.
4. **Native input:** current inputs, current parameters/predictions, adaptation
   loss, and labels only when queried.
5. **Output/action:** prediction, adaptation update, and label-query/stopping
   action.
6. **Feedback/interaction:** online unlabeled observations plus sparse queried
   labels.
7. **Unavailable information:** clean deployment risk between labels, future
   shift, and a counterfactual no-adaptation trajectory.
8. **Target class:** safe adaptation/stopping and label use.
9. **Candidate stratum boundary:** sparse-label online adaptation monitoring.
10. **Why current ICLR could care—search rationale only:** online adaptation can
    improve or degrade deployed predictors and labels are costly.
11. **Theory-first suitability:** action and feedback can be typed, but the
    combined target contains two coupled decisions.
12. **Low-compute suitability:** finite streams are CPU-compatible.
13. **Historical eight-axis nearest families:** `R9-HX-053` (`R6-RS05`) is the
    same label-budget TTA adaptation/stopping interface with stream/sparse
    labels, unavailable clean risk, joint label complexity, and a double-bridge
    failure. `R9-HX-024` is the adjacent parameter-trajectory proxy lineage.
14. **Hard-exclusion check:** fails by exact lineage identity with `HX-053`; a
    new monitor name does not change learner input, action, feedback, target, or
    fatal double-bridge scope.
15. **Inactive-parent/process/warning check:** no process or warning status
    overrides the hard generation death.
16. **Why not a historical reopening:** it is a reopening; no material
    distinction survives the eight-axis comparison.
17. **Anticipated primary-source communities:** TTA and sequential monitoring
    sources already represented locally.
18. **Risk of source scarcity:** low.
19. **Risk of standard-mathematics manufacture:** medium.
20. **Risk of paper-first leakage:** high.
21. **Evidence confidence:** high.
22. **Candidate disposition:** `REJECT AT GENERATION — HARD HISTORICAL IDENTITY; NO REPLACEMENT`.

## Candidate-generation accounting

| Result | Count | IDs |
|---|---:|---|
| Attempted | 8 | `R9-DC01`–`R9-DC08` |
| Defensible for selector | 6 | `R9-DC01`–`R9-DC06` |
| Rejected at generation | 2 | `R9-DC07`, `R9-DC08` |
| Replacement or fill | 0 | none |

Six defensible candidates exceed the frozen minimum of four. This count gives
no scientific credit and does not imply that any future search will admit a
source lead or Object.
