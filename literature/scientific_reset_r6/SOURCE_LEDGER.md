# SCIENTIFIC-RESET-R6 Primary-Source Ledger

Each entry records the native setting/algorithm/access, assumptions, theorem or verified phenomenon, mechanism, limitation, claimed controller, mathematical ancestor, and relationship to R6. “Supports” means only that the phenomenon is source-native; it is not novelty credit.

## S1 — Search-policy feedback in inference scaling

### S1-01 — Inoue et al., *Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search* (2025)

- **Setting / algorithm / access:** LLM coding and engineering tasks; AB-MCTS chooses generation (“wider”) or refinement (“deeper”) using external feedback and model calls.
- **Assumptions / result:** feedback scores are available; adaptive branching empirically beats repeated sampling and standard MCTS on the tested systems.
- **Mechanism / controller:** posterior-style arm value plus a dynamic generate-arm decision; tree genealogy and external feedback control allocation.
- **Limitation / ancestor / R6 relation:** empirical and algorithmic, without a population characterization under correlated verifier errors; closest ancestors are Bayesian bandits, progressive widening and tree search. Supports S1 but makes a generic branching-process Program vulnerable to direct reduction.
- **Primary full text:** https://arxiv.org/pdf/2503.04412

### S1-02 — Yu, Li and Wang, *Scaling Flaws of Verifier-Guided Search in Mathematical Reasoning* (2025)

- **Setting / algorithm / access:** MATH/GSM8K reasoning with OVM/PRM-guided search and repeated-sampling baselines; verifier scores and generated paths are observable.
- **Assumptions / result:** imperfect verifiers misrank and prune valid paths; the guided advantage shrinks and can reverse with budget, especially OOD.
- **Mechanism / controller:** probability that verifier errors eliminate every valid genealogy; verifier reliability rather than nominal sample count.
- **Limitation / ancestor / R6 relation:** mostly empirical with simple mitigations; ancestors are selection bias and sequential testing. Supports an adaptive-dependence phenomenon but supplies no field-distinct theorem object by itself.
- **Primary full text:** https://arxiv.org/pdf/2502.00271

### S1-03 — Hooper et al., *ETS: Efficient Tree Search for Inference-Time Scaling* (2025)

- **Setting / algorithm / access:** process-reward tree search with explicit KV-cache cost and semantic coverage; generated partial trajectories and PRM scores are available.
- **Assumptions / result:** an LP cost balances diversity against shared prefixes; experiments reduce cache and raise throughput with small accuracy loss.
- **Mechanism / controller:** retained-node cost plus semantic coverage under shared genealogy.
- **Limitation / ancestor / R6 relation:** the optimization is explicitly an LP and the success claim is empirical; ancestors are facility selection and budgeted tree search. It is a collision for any R6 story based only on a new allocation LP.
- **Primary full text:** https://arxiv.org/pdf/2502.13575

## S2 — Query-dependent KV-cache retention

### S2-01 — Xu, Goyal and Choi, *RefreshKV: Updating Small KV Cache During Long-form Generation* (ACL 2025)

- **Setting / algorithm / access:** long-context, long-form generation; periodic full-context attention refreshes a small working KV cache.
- **Assumptions / result:** off-the-shelf model plus occasional access to the full input cache; refreshing prevents the rapid degradation of irrevocable eviction.
- **Mechanism / controller:** future-use information revealed by later attention patterns; refresh frequency and retained subset.
- **Limitation / ancestor / R6 relation:** full-context refresh is an extra access channel; ancestors are paging with refresh and working-memory models. It supports structured future access but blocks a theorem that silently assumes discarded tokens are recoverable.
- **Primary full text:** https://aclanthology.org/2025.acl-long.1211.pdf

### S2-02 — Tang et al., *RazorAttention: Efficient KV Cache Compression through Retrieval Heads* (ICLR 2025)

- **Setting / algorithm / access:** head-specific KV retention in long-context LLM inference; retrieval heads keep full remote cache, local heads use compressed cache and a compensation token.
- **Assumptions / result:** few heads perform global retrieval; more than 70% cache reduction is reported without noticeable tested loss.
- **Mechanism / controller:** retrieval-head identity and head-specific effective scope.
- **Limitation / ancestor / R6 relation:** retrieval heads are profiled empirically and the method preserves a full cache for them; ancestors are heterogeneous caching and sparse attention. It collides with any “all heads share one sufficiency statistic” story.
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2025/file/2a98af4fea6a24b73af7b588ca95f755-Paper-Conference.pdf

### S2-03 — Li et al., *SnapKV: LLM Knows What You Are Looking for before Generation* (NeurIPS 2024)

- **Setting / algorithm / access:** one-shot prompt-cache compression; an observation window containing the end of the prompt estimates head-wise important positions.
- **Assumptions / result:** generation attention resembles attention in the observation window; clustered selected positions retain performance on tested long-context tasks.
- **Mechanism / controller:** query-visible observation-window attention.
- **Limitation / ancestor / R6 relation:** the query is present before compression and the stability premise is empirical; ancestors are query-aware top-k retrieval. This is the closest algorithmic substrate for a query-closure Program.
- **Primary full text:** https://proceedings.neurips.cc/paper_files/paper/2024/file/28ab418242603e0f7323e54185d19bde-Paper-Conference.pdf

### S2-04 — Fu et al., *Not All Heads Matter: A Head-Level KV Cache Compression Method with Integrated Retrieval and Reasoning* (ICLR 2025)

- **Setting / algorithm / access:** HeadKV/HeadKV-R2 allocate cache per attention head using retrieval and contextual-reasoning importance estimates.
- **Assumptions / result:** head roles are sufficiently stable to profile; strong low-budget empirical retention is reported.
- **Mechanism / controller:** head-wise budget and reasoning-aware importance rather than one global token score.
- **Limitation / ancestor / R6 relation:** importance comes from benchmark/profiling signals and lacks a necessity–sufficiency theorem; ancestors are resource allocation across heterogeneous channels. Supports the native importance of head-dependent access.
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2025/file/f649556471416b35e60ae0de7c1e3619-Paper-Conference.pdf

### S2-05 — Luo, Liang and Xuan, *How Query Visibility Changes KV-Cache Compression Rankings: A Matched-Budget Audit* (2026)

- **Setting / algorithm / access:** matched query-aware versus query-agnostic cache compression on open 7–9B models.
- **Assumptions / result:** model, budget, instances and decoding are fixed; changing whether the query is visible changes rankings, and the effect orders with query content in the scoring rule.
- **Mechanism / controller:** query visibility to the compression score; the paper labels the ordering a mechanistic hypothesis, not a fitted law.
- **Limitation / ancestor / R6 relation:** audit rather than theorem; backend and tokenizer hazards are explicitly controlled. It directly occupies the empirical centerpiece of R6-P02 and sharply lowers the residual to a standard pointer-access theorem.
- **Primary full text:** https://arxiv.org/pdf/2607.11942

## S3 — Learned state reuse and compositional generation

### S3-01 — Huang et al., *A Formal Framework for Understanding Length Generalization in Transformers* (ICLR 2025)

- **Setting / algorithm / access:** causal transformers with learned absolute positions and an idealized norm-regularized inference rule.
- **Assumptions / result:** characterizes functions identifiable from sufficiently long training inputs and proves length generalization for a rich family.
- **Mechanism / controller:** identifiability under the regularizer and restricted use of position.
- **Limitation / ancestor / R6 relation:** idealized inference and position-centric formulation; ancestors are formal languages and regularized identification. It blocks a vague “transformers reuse finite state” characterization without a distinct learned-computation object.
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2025/file/928170bcb050fe64a63fe781b82265aa-Paper-Conference.pdf

### S3-02 — Thomm et al., *Limits of Transformer Language Models on Learning to Compose Algorithms* (NeurIPS 2024)

- **Setting / algorithm / access:** trained LLaMA and prompted frontier models on discrete subtask composition; samples and training/prompt access are native.
- **Assumptions / result:** composition is empirically sample inefficient; a complexity-based analysis supports memorization difficulty for feed-forward models.
- **Mechanism / controller:** number and complexity of primitive combinations.
- **Limitation / ancestor / R6 relation:** the theory is not an exact transformer state-reuse characterization; ancestor is circuit/sample complexity. Supports importance but creates a direct collision for a generic compositional-sample-complexity lower bound.
- **Primary full text:** https://proceedings.neurips.cc/paper_files/paper/2024/file/0e797d5139ad94fc2dc2080c09119f29-Paper-Conference.pdf

### S3-03 — Huang et al., *Transformers Provably Learn Chain-of-Thought Reasoning with Length Generalization* (NeurIPS 2025)

- **Setting / algorithm / access:** synthetic state tracking learned by gradient descent with CoT and recursive self-training.
- **Assumptions / result:** algebraic group-action structure controls attention concentration and extrapolation; recursive self-training expands solvable length.
- **Mechanism / controller:** retrieval robustness plus whether the group action is simply transitive versus symmetric.
- **Limitation / ancestor / R6 relation:** structured synthetic tasks and a long optimization proof; ancestors are group actions, circuits and attention concentration. It directly occupies a strong version of state-reuse/length-generalization theory.
- **Primary full text:** https://arxiv.org/pdf/2511.07378

### S3-04 — Song, Xu and Zhong, *Out-of-distribution Generalization via Composition: A Lens through Induction Heads in Transformers* (2024)

- **Setting / algorithm / access:** two-layer transformer/induction-head composition on hidden-rule OOD tasks; internal representations are inspected.
- **Assumptions / result:** two attention layers compose learned rules; a shared latent subspace bridges early and late layers.
- **Mechanism / controller:** common bridge representation and induction-head composition.
- **Limitation / ancestor / R6 relation:** empirical/synthetic evidence with limited exact guarantees; ancestors are subspace alignment and function composition. Collides with a Program whose only residue is a new “reuse subspace.”
- **Primary full text:** https://arxiv.org/pdf/2408.09503

## S4 — Nonlinear feature formation under order/mixture schedule

### S4-01 — Elgaar and Amiri, *Curriculum Learning for LLM Pretraining: An Analysis of Learning Dynamics* (2026)

- **Setting / algorithm / access:** single-epoch pretraining from 14M to 1B parameters under linguistic curricula versus random order.
- **Assumptions / result:** curricula mostly change time spent in shared latent phases; order direction changes accuracy/stability, with smaller effects at scale.
- **Mechanism / controller:** exposure timing, gradient-noise scale and output-head saturation.
- **Limitation / ancestor / R6 relation:** largely empirical and the idealized explanation is variance/saturation, not nonlinear feature creation. It supports the native order phenomenon while warning against claiming new phases.
- **Primary full text:** https://arxiv.org/pdf/2601.21698

### S4-02 — Kunin et al., *Alternating Gradient Flows: A Theory of Feature Learning in Two-layer Neural Networks* (2025)

- **Setting / algorithm / access:** small-initialization two-layer networks; AGF alternates dormant-neuron utility maximization and active-feature cost minimization.
- **Assumptions / result:** predicts order, timing and size of feature-activation loss drops; complete dynamics are proved in selected diagonal/quadratic settings.
- **Mechanism / controller:** utility ordering of dormant features and active-set transitions.
- **Limitation / ancestor / R6 relation:** exact results rely on special architectures/tasks; ancestors are singular perturbation and saddle-to-saddle flows. It is the nearest structural collision for an activation-order theorem.
- **Primary full text:** https://arxiv.org/pdf/2506.06489

### S4-03 — Boursier and Flammarion, *Early Alignment in Two-Layer Networks Training Is a Two-Edged Sword* (JMLR 2025)

- **Setting / algorithm / access:** one-hidden-layer ReLU networks with small initialization under gradient flow.
- **Assumptions / result:** early neurons align with key directions and induce sparsity, but an explicit dataset can drive an overparameterized network to a spurious stationary point.
- **Mechanism / controller:** alignment directions and activation/sign geometry.
- **Limitation / ancestor / R6 relation:** continuous-time early dynamics and specially structured data; ancestors are implicit bias and piecewise-smooth flows. It occupies much of a “feature gating causes path dependence” explanation.
- **Primary full text:** https://jmlr.org/papers/volume26/24-1523/24-1523.pdf

### S4-04 — Luo et al., *How Learning Rate Decay Wastes Your Best Data in Curriculum-Based LLM Pretraining* (ICLR 2026)

- **Setting / algorithm / access:** quality-ordered LLM pretraining under constant or decaying learning rates; schedule and data quality order are known.
- **Assumptions / result:** ascending curricula outperform random order at constant LR but decay suppresses the advantage; a 2D quadratic analysis explains LR as implicit data importance and motivates averaging/moderate decay.
- **Mechanism / controller:** alignment of exposure quality with effective step-size mass.
- **Limitation / ancestor / R6 relation:** the exact theorem is quadratic/fixed-feature, not representation creation. It directly absorbs any R6 claim based only on weighted exposure, leaving nonlinear activation as the required residue.
- **Primary full text:** https://arxiv.org/pdf/2511.18903

## S5 — Conditioning feedback in generative dynamics

### S5-01 — Sun et al., *Inner Classifier-Free Guidance and Its Taylor Expansion for Diffusion Models* (ICLR 2024)

- **Setting / algorithm / access:** conditional/unconditional diffusion predictors with structured continuous conditions; ICFG and Taylor implementations use model evaluations.
- **Assumptions / result:** CFG is a first-order expansion of inner guidance on the condition cone; a second-order implementation adds information.
- **Mechanism / controller:** condition-space Taylor order and geometry.
- **Limitation / ancestor / R6 relation:** structured continuous-condition assumption and Taylor mechanism; it directly kills a Program whose only idea is “CFG misses higher-order terms.”
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2024/file/1269a9f5a4839c0fb80ed80abd973b84-Paper-Conference.pdf

### S5-02 — Shen et al., *Understanding and Improving Training-free Loss-based Diffusion Guidance* (NeurIPS 2024)

- **Setting / algorithm / access:** pretrained diffusion plus an off-the-shelf clean-image loss network; no time-dependent classifier training.
- **Assumptions / result:** guidance decreases an optimization loss but suffers gradient misalignment and slower convergence; augmentation and Polyak steps mitigate it.
- **Mechanism / controller:** alignment and smoothness of the guidance gradient.
- **Limitation / ancestor / R6 relation:** optimization-style bounds do not identify exact generated laws; ancestors are smooth nonconvex descent and PL analyses. It absorbs a generic descent/misalignment Program.
- **Primary full text:** https://proceedings.neurips.cc/paper_files/paper/2024/file/c4edc5113b4ffd4632718558fb66b9ef-Paper-Conference.pdf

### S5-03 — Koulischer et al., *Feedback Guidance of Diffusion Models* (NeurIPS 2025)

- **Setting / algorithm / access:** conditional diffusion with a state-dependent guidance coefficient derived from the model's own conditional-signal estimate.
- **Assumptions / result:** an additive corruption model yields self-regulating guidance; experiments show time- and prompt-dependent guidance.
- **Mechanism / controller:** state feedback estimating whether a trajectory looks unconditional.
- **Limitation / ancestor / R6 relation:** the corruption model is strong and the feedback derivation is already explicit; ancestors are feedback control and Bayesian correction. It directly occupies the intended S5 conditioning-feedback object.
- **Primary full text:** https://arxiv.org/abs/2506.06085

### S5-04 — Li, Wang and Qu, *Towards Understanding the Mechanisms of Classifier-Free Guidance* (NeurIPS 2025)

- **Setting / algorithm / access:** linear Gaussian diffusion analyzed exactly, then compared with nonlinear deep diffusion.
- **Assumptions / result:** mean shift plus positive/negative contrastive principal components explain linear CFG; linear and nonlinear behavior diverge at low noise.
- **Mechanism / controller:** covariance contrast and the linear-to-nonlinear noise regime.
- **Limitation / ancestor / R6 relation:** exact claims are linear/Gaussian and nonlinear claims are mechanistic evidence; ancestors are linear ODEs and generalized eigenspaces. It absorbs spectral/linear candidate explanations while marking the nonlinear remainder as a separate bridge.
- **Primary full text:** https://arxiv.org/abs/2505.19210

## S6 — Discrete module composition under activation-dependent interference

### S6-01 — Araujo, Moens and Tuytelaars, *Learning to Route for Dynamic Adapter Composition in Continual Learning with Language Models* (EMNLP Findings 2024)

- **Setting / algorithm / access:** isolated PEFT modules, a small memory of prior examples and an input router used before inference.
- **Assumptions / result:** learned routing composes adapters more effectively than similarity proxies on tested continual-learning tasks.
- **Mechanism / controller:** input-dependent routing learned from memory.
- **Limitation / ancestor / R6 relation:** empirical algorithm and labeled memory; ancestors are mixture-of-experts gating. It occupies the direct algorithmic story of adaptive module selection.
- **Primary full text:** https://aclanthology.org/2024.findings-emnlp.38.pdf

### S6-02 — Fang et al., *To See a World in a Spark of Neuron: Disentangling Multi-task Interference for Training-free Model Merging* (EMNLP 2025)

- **Setting / algorithm / access:** task vectors and pretrained/fine-tuned weights; neuronal subspaces separate input sensitivity and task adaptability.
- **Assumptions / result:** activation/connectivity-aware NeuroMerging reduces empirical multi-task interference.
- **Mechanism / controller:** task-specific neuronal activation subspaces.
- **Limitation / ancestor / R6 relation:** decomposition and gains are empirical; ancestors are subspace decomposition and pruning. It directly occupies activation-aware interference, shrinking R6-P06's residual.
- **Primary full text:** https://aclanthology.org/2025.emnlp-main.793.pdf

### S6-03 — Yoshida et al., *Mastering Task Arithmetic: tau-Jacobian Product as a Key Indicator for Weight Disentanglement* (ICLR 2025)

- **Setting / algorithm / access:** pretrained model, task vectors, datasets and model Jacobians; tau-Jp regularization is applied while fine-tuning.
- **Assumptions / result:** in the NTK approximation, cross-task tau-Jacobian products characterize zero weight-disentanglement error; regularization reduces empirical interference.
- **Mechanism / controller:** cross-task task-vector/Jacobian products.
- **Limitation / ancestor / R6 relation:** exact relationship is a linearization and the finite-width story is empirical; ancestors are NTK and orthogonality. It kills any R6-P06 theorem based only on Jacobian/subspace overlap.
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2025/file/47fee9cd8a252161dec7cb48ec0ca2f2-Paper-Conference.pdf

### S6-04 — Schug et al., *Discovering Modular Solutions That Generalize Compositionally* (ICLR 2024)

- **Setting / algorithm / access:** modular teacher-student hypernetworks with multiplicative interactions and task demonstrations.
- **Assumptions / result:** modules are identifiable up to a linear transform under stated combination conditions without observing exponentially many combinations.
- **Mechanism / controller:** module identifiability from the combination design.
- **Limitation / ancestor / R6 relation:** controlled teacher-student setting and demonstrational identifiability; ancestors are tensor/factor identifiability. It directly collides with generic modular identifiability claims.
- **Primary full text:** https://proceedings.iclr.cc/paper_files/paper/2024/file/6b40b312ce4933f4f2d1ac0b0b6b07f7-Paper-Conference.pdf

