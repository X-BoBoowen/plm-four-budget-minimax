# SOURCE-RESET-R4 Source Frame

**Status:** `FROZEN — PRE-SEARCH`  
**Freeze time:** `2026-08-11T17:24:20.5807186+08:00`  
**Date window:** 2023-01-01 through 2026-08-11, except necessary theorem ancestors.  
**Venue/community emphasis:** ICLR, NeurIPS, ICML, COLT, AISTATS and primary arXiv/OpenReview versions of current theorem-bearing work.

## 1. Eight offline candidate thematic strata

| Raw ID | Candidate stratum | Native interface | One-bridge prospect | Historical risk | Offline disposition |
|---|---|---|---|---|---|
| RS-A | Attention/transformer/ICL task composition and length mechanisms | token sequence, explicit architecture, training distribution | structural condition linking learned primitive behavior to compositional or longer-length behavior | long-context degradation, universal history, expressivity-to-learnability | SELECT |
| RS-B | Diffusion/flow/score sampling error propagation and mode coverage | samples or score oracle under a declared diffusion/flow sampler | one stability/transport lemma converting native estimation error to distributional coverage | singular diffusion-versus-flow normalization | SELECT |
| RS-C | Sparse MoE capacity, routing dynamics, and load mechanisms | token features, experts, router logits, capacity rule | one dynamical/capacity certificate for collapse or stable balanced routing | routing-proxy and causal-expert-importance lineage | SELECT |
| RS-D | Self-supervised/contrastive feature learning and implicit bias | paired/augmented data, explicit loss, gradient dynamics | one structural bridge from augmentation/data geometry to recovered representation | finite-width crossover, neural collapse, SAE identity | SELECT |
| RS-E | Non-Adam normalization and scale-invariant optimization dynamics | stochastic gradients and explicit normalization/parameterization | one invariant-geometry lemma explaining effective step dynamics | CRITADAM, affine commutator, optimizer-scaling lineages | SELECT |
| RS-F | Online/test-time adaptation and uncertainty under native feedback and shift | declared unlabeled/labeled feedback stream and predictor state | one observability/stability quantity controlling safe adaptation | parameter-portrait TTA, adaptive abstention, conformal lineages | SELECT WITH STRICT EXCLUSION |
| RS-G | Autoregressive long-horizon error accumulation and length extrapolation | conditional next-token model and sequence law | possible local-to-global accumulation lemma | long-context degradation, parallel decoding, sequence expressivity | REJECT BEFORE SEARCH: exact-lineage density and likely transfer bridge |
| RS-H | Modular/continual fine-tuning interference and sparse reusable features | task stream, module/feature activations, update rule | possible interference certificate | LoRA, merging, SAE, continual-forgetting lineages | REJECT BEFORE SEARCH: representation plus optimization is likely two-bridge |

Selected strata are R4-S1 through R4-S6 corresponding to RS-A through RS-F. IDs are labels, not ranks.

## 2. Frozen discovery-query semantics (24 total)

Each semantic is a bounded primary-paper query, not a claim. Search strings may receive only spelling, venue-site, or URL syntax adjustments; the scientific relation, object, and date/venue intent are immutable.

### R4-S1 — Attention/transformer/ICL composition and length mechanisms

- Q-S1-1: 2023--2026 primary theorem giving sufficient conditions for transformer length generalization on algorithmic/compositional tasks, including the exact training/test length quantifiers.
- Q-S1-2: 2023--2026 primary lower bound or counterexample showing failure of transformer or attention length generalization despite interpolation/generalization on the training-length support.
- Q-S1-3: 2023--2026 primary theorem on in-context learning of compositional or sequential tasks whose limitation identifies a missing local-to-global structural condition.
- Q-S1-4: theorem ancestor or current primary result comparing transformer architecture/training access with finite-state, automata, or algorithmic generalization, with explicit learnability rather than expressivity alone.

### R4-S2 — Diffusion/flow/score sampling error and mode coverage

- Q-S2-1: 2023--2026 primary theorem converting score-estimation error into total-variation, KL, Wasserstein, or mode-coverage guarantees for a specified diffusion sampler.
- Q-S2-2: 2023--2026 primary lower bound/counterexample for score-based sampling under small native score error but poor distributional or mode behavior.
- Q-S2-3: 2023--2026 primary theorem on flow matching probability paths with an explicit error-propagation/stability dependency and a stated regularity bottleneck.
- Q-S2-4: primary theorem ancestor or current result giving necessity, sharpness, or impossibility for native score/velocity access rather than comparing singular normalizations.

### R4-S3 — Sparse MoE capacity, routing dynamics, and load mechanisms

- Q-S3-1: 2023--2026 primary theorem for sparse MoE routing/load balancing under explicit capacity and token distribution assumptions.
- Q-S3-2: 2023--2026 primary theorem or counterexample on expert collapse, specialization, or load imbalance arising from training dynamics rather than a post-hoc router proxy.
- Q-S3-3: 2023--2026 primary result isolating the effect of top-k routing or capacity constraints on approximation, optimization, or statistical performance.
- Q-S3-4: theorem ancestor or current primary work with an exact finite MoE model and a source-stated unresolved link between local routing updates and global expert utilization.

### R4-S4 — Self-supervised/contrastive feature learning and implicit bias

- Q-S4-1: 2023--2026 primary theorem identifying which latent/data features contrastive or non-contrastive learning recovers under explicit augmentations.
- Q-S4-2: 2023--2026 primary theorem/counterexample showing augmentation-induced feature suppression, shortcut selection, or non-identifiability under a native SSL objective.
- Q-S4-3: 2023--2026 primary theorem on gradient-dynamics implicit bias in contrastive/self-supervised learning, with explicit initialization and finite/infinite-time quantifiers.
- Q-S4-4: theorem ancestor or current result connecting source-native augmentation geometry to downstream linear prediction, while exposing one missing structural sufficiency/necessity link.

### R4-S5 — Non-Adam normalization and scale-invariant optimization dynamics

- Q-S5-1: 2023--2026 primary theorem on gradient descent/SGD for scale-invariant or normalized neural parameters, excluding Adam/CRITADAM.
- Q-S5-2: 2023--2026 primary theorem/counterexample for weight decay plus normalization showing a qualitative training-dynamics transition under native parameters.
- Q-S5-3: 2023--2026 primary result deriving an implicit adaptive learning rate or geometric bias from normalization with explicit stochastic/noise assumptions.
- Q-S5-4: theorem ancestor or current primary work whose exact limitation leaves one invariant-geometry bridge between local normalized updates and a central ML outcome.

### R4-S6 — Online/test-time adaptation and uncertainty under shift

- Q-S6-1: 2023--2026 primary theorem for test-time/online adaptation under an explicit observable feedback model, with safety or regret under distribution shift.
- Q-S6-2: 2023--2026 primary lower bound/counterexample showing unsafe adaptation or unlearnability under unlabeled shift without hidden labels or oracle access.
- Q-S6-3: 2023--2026 primary theorem for calibration/uncertainty under adaptive or nonstationary shift that identifies an observable controlling process.
- Q-S6-4: theorem ancestor or current result separating detectability of shift from beneficial adaptation in one native input model, without reopening conformal-validity or parameter-portrait lineages.

## 3. Frozen targeted-collision semantics

For each Card surviving G0--G7, at most two successful primary full texts may be consumed from the six-paper collision reserve:

1. **Closest-object query:** exact central mathematical object plus two formulation synonyms, restricted to theorem/characterization/lower-bound results.
2. **Backward/forward query:** source theorem name or title plus the proposed residual and its nearest adjacent mathematical community, including 2025--2026 follow-ons.

The comparison fields are fixed by G8. A search non-hit gives no novelty credit.

## 4. Source hierarchy

Official proceedings or publisher full text > author-hosted accepted manuscript > arXiv/OpenReview primary manuscript. Search engines, Semantic Scholar, DBLP, bibliographies, abstracts, and snippets are locators only.
