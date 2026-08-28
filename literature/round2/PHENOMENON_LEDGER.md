# Round 2 Phenomenon Ledger

Evidence labels follow the frozen protocol.  Source keys refer to
`SOURCE_LEDGER.md` and the global bibliography.

## P-R2-01 — Long-context degradation is mechanistically heterogeneous

- **Observed ML phenomenon:** models that succeed within training length can
  degrade under longer sequences; sparse retrieval can extrapolate on planted
  tasks while multi-key/natural-language performance remains weak.
- **Why ICLR cares:** context scaling changes architecture and data design.
- **Primary evidence:** `golowich25a`, `vasylenko2026longcontext`,
  `buitrago25a`, `chen25ar`, `hu25v` (**VERIFIED RESULT**).
- **Reproducibility/status:** published/accepted primary records; synthetic
  generators are reproducible, frontier-model transfer is not guaranteed.
- **Current explanations:** dependency sparsity, attention dilution,
  positional distribution shift, and recurrent state coverage.
- **Competing predictions:** fixing dependency count while increasing
  distractors isolates dilution; fixing content while shifting positions tests
  positional OOD; broadening hidden-state support tests recurrent coverage.
- **Observable quantities:** generator dependency set, attention support and
  entropy, logit margin, position support, hidden-state coverage, accuracy.
- **Unexplained:** which mechanism dominates under matched data/model/compute.
- **CPU toy:** yes; **benchmark-specificity risk:** high.

## P-R2-02 — MoE routing statistics can fail as causal importance proxies

- **Observed:** in high-redundancy MoEs, routing utilization/activation/weight
  summaries need not predict ablation loss; balance design changes measured
  specialization; hard-token routes can be counterfactually suboptimal.
- **Why ICLR cares:** pruning, interpretability and conditional-compute design
  rely on these proxies.
- **Evidence:** `qiu2025demons`, `guo2025advancing`, `wang2026myth`,
  `engmann2026observation`, `yoon2026misrouted` (**VERIFIED RESULT**).
- **Status:** mix of ACL/NeurIPS publications and clearly labeled 2026
  preprints/non-archival workshop paper.
- **Explanations:** balance-induced homogenization; hidden-state geometry;
  latent domain clusters; redundant expert committees.
- **Distinguishing variation:** jointly vary `k/E`, expert count, cluster
  separation and batch/global balancing; measure proxy-to-ablation calibration.
- **Observables:** MaxVio/load, route entropy, weights, activation norms,
  hidden geometry and per-token ablation `delta loss`.
- **Unexplained:** whether a reproducible low-redundancy regime restores proxy validity.
- **CPU toy:** yes for small MoEs; **benchmark risk:** medium/high without one
  released-model confirmation.

## P-R2-03 — Multistage deletion is path dependent

- **Observed:** stage order changes unlearning outcomes; local forget-gradient
  methods cannot universally recover a retrained model; sequential edits can
  collapse abruptly.
- **Why ICLR cares:** post-training is inherently multistage, while deletion
  promises are commonly stated as if the final model summarized training.
- **Evidence:** `doan2021ntk`, `li2025catastrophic`, `gupta2024editing`,
  `block2025unlearning`, `yu2025impossibility` (**VERIFIED RESULT**).
- **Explanations:** tangent-space interference, feature acquisition/erasure,
  optimizer path dependence and layer incompatibility.
- **Distinguishing variation:** permute identical stages while fixing final
  loss/data multiset; vary allowed trace information.
- **Observables:** declared stage maps, checkpoints, Jacobian/Hessian sketches,
  gradients, final parameters and retrain-evaluation distance.
- **Unexplained:** which compressed history statistic is sufficient or
  necessarily insufficient for a declared multistage learner.
- **CPU toy:** exact linear/quadratic maps; **benchmark risk:** high if results
  stop at rollback-equivalent checkpoints.

## P-R2-04 — Privacy observables are not interchangeable

- **Observed:** loss membership, verbatim completion, extraction, attribute
  inference and DP leakage can move differently; alignment suppresses output
  without removing information.
- **Why ICLR cares:** audit claims affect privacy conclusions.
- **Evidence:** `panda2025privacy`, `sander2025verbatim`,
  `mangaokar2025member`, `zhang2025cannot`, `nasr2025scalable`.
- **Explanations/variation:** repetition, uniqueness, prompt/decoding, model
  capability, instruction tuning and query budget; intervene with planted
  canaries or realignment.
- **Observables:** log probabilities, generated strings, known-canary
  membership and bounded query transcripts.
- **Unexplained:** retrospective natural-record truth under ordinary black-box
  access, but the native null distribution is absent.
- **CPU toy:** possible but not probative; **benchmark risk:** fatal interface mismatch.

## P-R2-05 — PEFT efficiency has distinct rank, bit and sparsity mechanisms

- **Observed:** low-rank expressivity/optimization, quantization error and
  hardware sparsity speedups obey different regimes.
- **Why ICLR cares:** adaptation cost is central.
- **Evidence:** `zeng2024expressive`, `dayi25a`, `li25bm`, `khaki25a`,
  `zhou25ak`.
- **Competing predictions:** spectrum-based rank sufficiency, feature-learning
  dynamics, sensitivity to quantization and kernel-dependent sparsity.
- **Observables:** spectra, activations, bits, sparsity, loss, FLOPs and latency.
- **Unexplained:** transferable joint allocation, whose target requires the
  exhaustive task/hardware sweep it is meant to avoid.
- **CPU toy:** partial; **benchmark risk:** high and hardware-specific.

## P-R2-06 — Algorithmic-reasoning generalization depends on test construction

- **Observed:** reasoners degrade with graph size/numeric range, while discrete
  execution and causal regularization change extrapolation.
- **Evidence:** `velickovic2022clrs`, `bevilacqua2023causal`,
  `mirjanic2024latent`, `rodionov2025discrete`, `aggarwal2025rethinking`.
- **Explanations:** learned execution, latent range coverage, representation
  extrapolation and benchmark leakage.
- **Distinguishing variation/observables:** matched algorithm with controlled
  size/range and intermediate traces.
- **Unexplained:** behavioral evidence does not identify a unique internal algorithm.
- **CPU toy:** yes; **benchmark risk:** high.

## P-R2-07 — Sparse-autoencoder features are intervention-useful but unstable

- **Observed:** SAE features split, absorb and vary across runs; proxy metrics
  do not reliably predict causal use; neuron-basis circuits can be sparser.
- **Evidence:** `makelov2025principled`, `karvonen2025saebench`,
  `nelson2026identifiable`, `arora2026circuits`.
- **Explanations:** dictionary nonidentifiability, optimization choice,
  superposition and basis mismatch.
- **Observables:** reconstruction/sparsity scores, activation patterns and
  interventions; cross-run “same feature” is not natively defined.
- **Unexplained:** an observable equivalence relation that also preserves causal circuits.
- **CPU toy:** yes; **benchmark risk:** high, and two breakthroughs are needed.

## P-R2-08 — Test-time adaptation is conditionally helpful and risky

- **Observed:** TTA depends on shift, batch/order, objective and base model; it
  can increase risk; recent work monitors dynamics and failures.
- **Evidence:** `sun2020ttt`, `zhao2023pitfalls`, `lee2025parameter`,
  `schirmer2025monitoring`, `sheng2025illusion`.
- **Explanations:** entropy/objective alignment, optimization drift,
  parameter-state dynamics and shift identifiability.
- **Observables:** predictions, gradients, parameter trajectories and risk
  proxies; raw parameter portraits change under reparameterization.
- **Unexplained:** invariant predictor of helpful versus harmful adaptation.
- **CPU toy:** yes; **benchmark risk:** medium/high; invariant replacement plus
  practical superiority is a double breakthrough.

## P-R2-09 — Dependency structure controls parallel discrete decoding

- **Observed:** adaptive token order and conditional independence can sharply
  accelerate masked-model sampling; entropy order is not uniformly optimal.
- **Evidence:** `kim2025ordering`, `benhamu2025entropy`,
  `azangulov2026parallel`, `ringel2026dependency`, `anari2026autospeculation`,
  `bansal2026randomwalks`, `guo2026selfspeculative`.
- **Explanations/observables:** conditional entropy, dependency graph,
  subadditivity and conditional-marginal query complexity.
- **Unexplained residue:** lower-bound variants remain, but the clean finite
  interface and random-walk sandbox are already occupied.
- **CPU toy:** excellent; **benchmark risk:** low; **collision risk:** fatal.

## P-R2-10 — Curriculum order and learning-rate decay interact

- **Observed:** ascending quality order helps under constant LR but its
  advantage collapses under aggressive decay; moderate decay/model averaging
  can restore gains.
- **Why ICLR cares:** data scheduling and optimizer scheduling are co-designed
  in LLM pretraining.
- **Evidence:** `luo2026curriculum` (**VERIFIED RESULT**, ICLR 2026), supported
  by `ye2025mixing`, `shukor2025mixtures`, `elgaar2026curriculum`.
- **Current explanation:** LR is an implicit exposure weight for late, high-quality data.
- **Competing explanation:** ordered products of sample Hessian update maps are
  noncommutative, so matched scalar exposure can still yield different outcomes.
- **Distinguishing variation:** two quadratic domains with matched cumulative
  step exposure, once with commuting and once with noncommuting Hessians.
- **Observables:** finite loss matrices/vectors, LR sequence, data permutation,
  exact iterate and evaluation loss.
- **Unexplained:** when scalar weighting is sufficient and when curvature order
  adds an irreducible effect.
- **CPU toy:** exact symbolic/rational recursion; **benchmark risk:** medium,
  because a pure shuffling-SGD result must remain tied to the LLM phenomenon.
