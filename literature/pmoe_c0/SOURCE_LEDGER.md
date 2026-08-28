# PMOE-C0 Primary-Source Ledger

## P00 — Controlling source

- **Work:** Chowdhury, Zhang, Wang, Liu, and Chen (2023), *Patch-level Routing
  in Mixture-of-Experts is Provably Sample-efficient for Convolutional Neural
  Networks*, ICML/PMLR 202.
- **URL:** https://proceedings.mlr.press/v202/chowdhury23a.html
- **Setting:** binary structured patch distribution; expert-choice top-`l`
  patch routing; two-layer ReLU CNN experts; fixed Gaussian output weights.
- **Algorithm/access:** `N` i.i.d. labeled samples; simultaneous minibatch SGD
  of router kernels and expert hidden weights in Algorithm 2.
- **Assumptions:** Section 4.2 separation model plus Assumption 4.4 for joint
  training.
- **Theorem/probability:** Theorem 4.5 gives a high-probability population
  accuracy guarantee at explicit polynomial scales, conditional on 4.4.
- **Routing notion:** all population inputs of each class include their
  discriminative patch at a weak maximum gate for an existential expert at
  every later time.
- **Joint experts:** yes.
- **Implies 4.4:** assumes it; does not prove it.
- **Exact audit:** the printed gate is inconsistent with its appendix use;
  ties are unspecified; `T'<T` does not guarantee the post-entry iterations
  needed by F.5.
- **Verdict:** source of the real dynamics question, but does not support the
  claimed verbatim end-to-end closure.

## S01 — Chen et al. (2022)

- **Title/authors/venue:** *Towards Understanding the Mixture-of-Experts Layer
  in Deep Learning*, Zixiang Chen, Yihe Deng, Yue Wu, Quanquan Gu, Yuanzhi Li;
  NeurIPS 2022.
- **URL:** https://proceedings.neurips.cc/paper_files/paper/2022/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html
- **Setting:** patched cluster-structured classification; top-1 selection
  across experts; two-layer cubic CNN experts.
- **Algorithm/access:** empirical logistic loss; zero router initialization,
  Gaussian expert initialization, per-step uniform routing noise; normalized
  expert GD and router GD are updated jointly.
- **Assumptions:** specific cluster-center and label-signal construction,
  polynomial dimensions, early stopping, overparameterization.
- **Theorem/probability:** Theorem 4.2, probability `1-o(1)`, zero training
  error, `o(1)` test error, nonempty expert groups, and high-probability correct
  cluster routing.
- **Routing notion:** input-level top-1 expert assignment by cluster.
- **Experts jointly trained:** yes.
- **Implies Assumption 4.4:** no; routing is over experts rather than patches,
  activation/training/data differ, and noisy exploration is essential.
- **Field difference:** closest established joint specialization precedent.
- **Collision verdict:** not equivalent, but sharply raises the paper floor.

## S02 — Dikkala et al. (2023)

- **Title/authors/venue:** *On the Benefits of Learning to Route in
  Mixture-of-Experts Models*, Nishanth Dikkala, Nikhil Ghosh, Raghu Meka, Rina
  Panigrahy, Nikhil Vyas, Xin Wang; EMNLP 2023.
- **URL:** https://aclanthology.org/2023.emnlp-main.583/
- **Setting:** clusterable inputs, especially spherical Gaussian mixtures;
  simplified softmax MoE with vector experts.
- **Algorithm/access:** population or empirical square-loss gradient descent;
  the `k`-cluster result initializes router weights from sampled inputs; the
  two-cluster result uses population GD and time-scale separation.
- **Assumptions:** balanced separated Gaussian mixtures and smart
  sample-based initialization for the general `k` result.
- **Theorem/probability:** informal Theorem 2 and its appendix proof route
  establish cluster routing with `Theta(d k log k)` samples and
  `O(k log k)` experts; Theorem 4 treats two truncated Gaussians.
- **Routing notion:** cluster-to-expert assignment, not patch selection.
- **Experts jointly trained:** trainable in the simplified model, though the
  proof exploits specialized initialization/time-scale structure.
- **Implies Assumption 4.4:** no.
- **Field difference:** latent-cluster routing rather than discriminative
  patch recovery.
- **Collision verdict:** non-equivalent.

## S03 — Kawata et al. (2025)

- **Title/authors/venue:** *Mixture of Experts Provably Detect and Learn the
  Latent Cluster Structure in Gradient-Based Learning*, Ryotaro Kawata,
  Kohsei Matsutani, Yuri Kinoshita, Naoki Nishikawa, Taiji Suzuki; ICML 2025.
- **URL:** https://proceedings.mlr.press/v267/kawata25a.html
- **Setting:** nonlinear regression with clustered single-index teacher tasks
  and a shared task; expert and router feature recovery.
- **Algorithm/access:** fresh samples and a four-phase algorithm: expert
  exploration, one-step router learning, reinitialized expert learning, then
  convex second-layer fitting; adaptive routing is used later.
- **Assumptions:** teacher/task-correlation/activation assumptions, large
  dimension and cluster signal.
- **Theorem/probability:** Theorem 4.6 gives population prediction error at
  most `epsilon` with probability at least `0.99`, at explicit sample/runtime
  scales. Lemma 4.10 gives signed router alignment after expert weak recovery.
- **Routing notion:** cluster-to-professional-expert assignment.
- **Experts jointly trained:** no; phases separate the central bootstrap.
- **Implies Assumption 4.4:** no.
- **Field difference:** explicitly demonstrates expert-first router recovery
  under staged access.
- **Collision verdict:** non-equivalent; evidence that the joint bootstrap is
  a genuine obligation.

## S04 — Liao and Kyrillidis (2025)

- **Title:** *Guided by the Experts: Provable Feature Learning Dynamic of
  Soft-Routed Mixture-of-Experts*.
- **URL:** https://arxiv.org/abs/2510.07205
- **Setting:** smooth soft-routed nonlinear student--teacher MoE under Gaussian
  inputs.
- **Algorithm/access:** gradient flow on population MSE; all experts are softly
  active, followed by pruning and fine-tuning.
- **Assumptions:** teacher separation, sigmoid condition, large dimension, and
  moderate overparameterization.
- **Theorem/probability:** Theorem 1 gives sequential recovery of an injective
  matching between teacher and student router--expert pairs within
  `O(sqrt(d))`; the displayed theorem uses a failure parameter `delta_P`, but
  does not separately state its probability clause in the theorem text.
- **Routing notion:** smooth router-parameter recovery, not hard top-`l`
  population patch inclusion.
- **Experts jointly trained:** yes during population gradient flow.
- **Implies Assumption 4.4:** no.
- **Field difference:** direct joint feature-learning precedent under a
  different access and smooth geometry.
- **Collision verdict:** non-equivalent; narrows the distinctive story to hard
  patch selection and finite-sample dynamics.

## S05 — Ahrac et al. (2026)

- **Title/authors:** *Routers Learn the Geometry of Their Experts: Geometric
  Coupling in Sparse Mixture-of-Experts*, Sagi Ahrac, Noya Hochwald, Mor Geva.
- **URL:** https://arxiv.org/abs/2605.12476
- **Setting/algorithm:** sparse language-model MoE trained from scratch;
  mechanistic gradient analysis plus 1B-model experiments and an online
  K-means router comparison.
- **Assumptions/theorem:** the full text derives shared input-directed gradient
  structure but states no population convergence theorem corresponding to
  proper routing.
- **Probability/routing notion:** empirical router-score/expert-activation
  association; no Assumption-4.4 probability event.
- **Experts jointly trained:** yes in the analyzed task-loss model.
- **Implies Assumption 4.4:** no.
- **Field difference:** geometric coupling and load-balancing interference,
  not discriminative patch recovery.
- **Collision verdict:** explanatory neighbor, not theorem collision.

## S06 — Li et al. (2025)

- **Title/authors:** *Mixture-of-Transformers Learn Faster: A Theoretical Study
  on Classification Problems*, Hongbo Li, Qinhang Wu, Sen Lin, Yingbin Liang,
  Ness B. Shroff.
- **URL:** https://arxiv.org/abs/2510.27004
- **Setting:** classification with transformer blocks as experts, top-1
  routing, class signals and noise tokens.
- **Algorithm/access:** a three-stage process trains FFNs, then attention, then
  FFNs again, while the gating network is updated throughout.
- **Assumptions/theorem:** Proposition 1 provides specialization and router
  convergence with probability `1-o(1)`; Theorem 1 gives expected loss at most
  `epsilon` after `O(log(1/epsilon))` final iterations.
- **Routing notion:** class-to-transformer assignment.
- **Experts jointly trained:** router is continuous, but expert components are
  stage-frozen and specialized sequentially.
- **Implies Assumption 4.4:** no.
- **Field difference:** transformer-level staged specialization, not native
  pMoE joint SGD or all-input patch inclusion.
- **Collision verdict:** non-equivalent.

## S07 — Wang et al. (2026)

- **Title/authors/venue:** *VER: Vision Expert Transformer for Robot Learning
  via Foundation Distillation and Dynamic Routing*, Yixiao Wang et al.; ICLR
  2026.
- **URL:** https://arxiv.org/abs/2510.05213
- **Setting:** frozen pretrained vision experts and a lightweight robot router;
  patchwise Top-`K` expert routing.
- **Algorithm/access:** staged distillation, then router-only task training;
  Curriculum Top-K Annealing is an added algorithmic device.
- **Assumptions/theorem:** Appendix B derives the active/inactive logit-gradient
  identity and gives a qualitative early-collapse mechanism. The successfully
  read full text does **not** label these statements as formal theorems.
- **Probability/routing notion:** empirical seed-sensitive expert usage on
  robot tasks, not a source-distribution theorem.
- **Experts jointly trained:** no; core experts are frozen during router
  learning.
- **Implies Assumption 4.4:** no.
- **Field difference:** directly supports the inactive-route starvation
  concern but changes access and algorithm.
- **Collision verdict:** no theorem collision; useful hostile mechanism.

## Ledger conclusion

No successfully read work proves Chowdhury et al.'s exact Assumption 4.4 under
their Algorithm 2 and source distribution. This is not a novelty certificate.
The neighboring literature already contains several joint or staged
specialization mechanisms, so a future paper would need a sharper hard-patch
selection characterization than technical assumption closure.

