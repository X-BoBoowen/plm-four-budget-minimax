# SOURCE-RESET-R4 Theorem-Level Source Ledger

## FT01 — Huang et al. (ICLR 2025)

- **Locator:** Definition 6; Theorem 7 (restated as Theorem 14); Appendix B.1.
- **Assumptions/quantifiers:** target function over finite alphabet; finite-precision hypothesis sequence; exact fit on all strings up to half the context; norm-minimizing idealized inference; bounded-regularizer sequence; target expressible by a periodic/local Limit Transformer.
- **Access:** complete input--output behavior over all bounded-length strings, not sampled SGD training.
- **Conclusion/dependencies:** eventual exact length generalization; compactness/finiteness of algorithms induced by bounded precision, width, depth, periodicity, and locality.
- **Limitation/residual relation:** practical SGD and subsampled training are explicitly outside the theorem; relative positional encodings are left open. This makes a practical-learning bridge distinct, but it is not a single bounded bridge under R4.
- **Primary URL:** https://arxiv.org/abs/2410.02140

## FT02 — Izzo, Nichani, and Lee (2025 manuscript)

- **Locator:** Theorems 4.1, 4.2, 5.2; Section 5 remarks and conclusion.
- **Assumptions/quantifiers:** pairs of local, periodic, translation-invariant Limit Transformers; finite- or infinite-precision regimes; finite vocabulary; norm/period/margin controls. The average-case result draws an i.i.d. token law from a Dirichlet prior.
- **Access:** uniform agreement on all strings through length N, or average agreement under the specified sequence law.
- **Conclusion/dependencies:** finite-precision one-layer threshold `N = O(max{2^(p/gamma), L^2 Delta^7 |Sigma|^6 tau^2 / epsilon^2})`; average-case threshold has explicit Dirichlet dependence; proof uses short-sequence simulation preserving attention sufficient statistics.
- **Limitation/residual relation:** minimal sequence-distribution regularity and Markov sources are stated as future directions; logit-margin dependence may be an artifact. A mere asymptotic-to-explicit-threshold project is already covered and is ineligible.
- **Primary URL:** https://arxiv.org/html/2510.27015

## FT03 — Chen et al. (ICLR 2023; theorem ancestor)

- **Locator:** Assumptions 1--3 and Theorem 2, Section 3.1; proof in Section 5.
- **Assumptions/quantifiers:** all noised target scores are L-Lipschitz; finite second moment `m_2`; per-time L2 score error at most `epsilon_score^2`; DDPM step `h <= c/L`.
- **Access:** approximate score at the discretization times.
- **Conclusion/dependencies:** TV is bounded by forward-process convergence plus `(L sqrt(d) h + L m_2 h) sqrt(T)` plus `epsilon_score sqrt(T)`; with standard choices, `N = ~Theta(L^2 d/epsilon^2)` and score error `~O(epsilon)` suffice.
- **Proof dependency:** reverse-process comparison/Girsanov-type control and discretization.
- **Limitation/residual relation:** global TV controls absolute event-mass error but does not by itself give relative retention of a mode whose mass is below the target TV tolerance.
- **Primary URL:** https://arxiv.org/abs/2209.11215

## FT04 — Zhang et al. (ICML 2024)

- **Locator:** Assumptions 3.1/3.4; Theorems 3.5 and 3.8 (numbered 3.7 in an earlier HTML rendering); proof sketches Sections 4.1--4.2.
- **Assumptions/quantifiers:** sub-Gaussian target for score estimation; beta-Sobolev density (`beta <= 2`) for the early-stopping TV rate; polynomial noising-time window.
- **Access:** i.i.d. target samples; a thresholded kernel score estimator.
- **Conclusion/dependencies:** cumulative score error `~O(n^-1 t_0^-d/2)` and sampling-to-`p_{t0}` TV `~O(n^-1/2 t_0^-d/4)`; Sobolev early stopping yields the near-minimax target rate.
- **Proof dependency:** density/gradient KDE split into high-, transition-, and low-density regions; score-moment/Renyi bounds; Fourier control of early stopping.
- **Limitation/residual relation:** low-density regions are controlled globally by moments; no mode-relative preservation certificate is supplied.
- **Primary URL:** https://arxiv.org/abs/2402.15602

## FT05 — Wainwright (COLT 2026)

- **Locator:** Theorems 1--2; Lemma 1; Sections 2.1.2 and 2.2.2--2.2.3.
- **Assumptions/quantifiers:** annealed score access; each constructed backward subproblem strongly log-concave; adaptive trajectory; multi-modal worst-case corollary assumes a uniform bound on conditional covariance operator norms.
- **Access:** exact or estimated annealed scores plus a strongly-log-concave black-box sampler.
- **Conclusion/dependencies:** reduction to K well-conditioned subproblems; error recursion includes local L2 score error divided by square-root strong convexity; multi-modal trajectory length is controlled by conditional covariances.
- **Proof dependency:** conditional Gaussian structure, covariance Hessian identities, and modular TV/KL composition.
- **Limitation/residual relation:** the global `B_max` covariance bound is called crude; a milder evolving geometric quantity is left open. This is close to any proposed mode-geometry object.
- **Primary URL:** https://proceedings.mlr.press/v336/wainwright26a.html

## FT06 — Chowdhury et al. (ICML 2023)

- **Locator:** data model Section 4.2; Assumption 4.4; Theorem 4.5; proof sketch Appendix C.
- **Assumptions/quantifiers:** each example has one class-discriminative unit patch and `n-1` irrelevant patches from separated pattern sets; top-l patch routing; ReLU experts; Gaussian initialization; fixed random output weights; mini-batch joint SGD. Theorem 4.5 assumes eventual proper routing.
- **Access:** labeled training samples and full model gradients.
- **Conclusion/dependencies:** conditional on Assumption 4.4, joint pMoE obtains a polynomial sample/model generalization guarantee. The paper states that proving Assumption 4.4 for joint training is left open.
- **Proof dependency:** proper routing removes irrelevant-patch interference, after which expert learning follows the source analysis.
- **Limitation/residual relation:** the missing router-entry statement is a single explicit dependency cut, but it is a universal distribution-level property over all future iterates.
- **Primary URL:** https://proceedings.mlr.press/v202/chowdhury23a.html

## FT07 — Han and Zhong (2025/2026 manuscript)

- **Locator:** Theorems 1, 9, 11, and 17; Sections 4--5.
- **Assumptions/quantifiers:** stylized deterministic fixed-affinity model for balance-band results; stochastic online model with regular affinity density/strong convexity conditions for regret.
- **Access:** token--expert affinities and the auxiliary-loss-free bias update.
- **Conclusion/dependencies:** exact Lagrangian change; finite entry and stability of an approximate load band in the stylized system; logarithmic expected regret under strong convexity.
- **Proof dependency:** assignment primal--dual structure and online convex optimization.
- **Limitation/residual relation:** task-loss-driven moving affinities and specialization/generalization are not controlled by the load theorem.
- **Primary URL:** https://arxiv.org/abs/2512.03915

## FT08 — Chen et al. (ICML 2026)

- **Locator:** Sections 3.1--3.2 and Appendix A.
- **Assumptions/quantifiers:** strictly convex symmetric differentiable potential of the population mean routing distribution; minibatch routing samples.
- **Access:** routing probabilities; an EMA dual statistic.
- **Conclusion/dependencies:** Fenchel duality turns population balance into a min--max objective; mirror ascent is exactly an EMA-style update through the mirror map.
- **Proof dependency:** standard convex duality/mirror descent; performance claims are empirical.
- **Limitation/residual relation:** choice of potential and its effect on specialization/dynamics is explicitly future work; population balance alone is not an end-to-end task guarantee.
- **Primary URL:** https://arxiv.org/abs/2605.15403

## FT09 — Xue et al. (ICML 2023)

- **Locator:** Section 5, especially Theorems 5.1--5.2; joint-loss results Section 6.
- **Assumptions/quantifiers:** a structured latent feature distribution, linear encoder, supervised/unsupervised contrastive losses, and minimum-norm global minimizer used as an SGD simplicity-bias proxy.
- **Access:** augmented samples and contrastive objective; semantic/nuisance decomposition belongs to the analysis.
- **Conclusion/dependencies:** limited embedding dimension or augmentation that preserves irrelevant features more strongly yields feature suppression; combined losses can avoid it in the model.
- **Proof dependency:** explicit minimum-norm minimizer geometry.
- **Limitation/residual relation:** the result is model-specific, but it already occupies a large fraction of any spectral feature-domination characterization.
- **Primary URL:** https://proceedings.mlr.press/v202/xue23d.html

## FT10 — Cui, Wen, and Wang (ICML 2025)

- **Locator:** Theorems 2.1, 2.4--2.7; Section 4.
- **Assumptions/quantifiers:** normalized representations, contrastive negative sampling, mean linear classifier; semantic-label assumption for interpreting particular augmentations.
- **Access:** augmented samples; supervised labels are used in the analytical risk definition, not SSL training.
- **Conclusion/dependencies:** downstream supervised risk is bounded by unsupervised contrastive risk, collision probability, and same-class/same-image augmentation-distance terms; empirical generalization follows by Rademacher control.
- **Proof dependency:** contrastive-risk decomposition and an intermediate supervised risk.
- **Limitation/residual relation:** augmentation geometry already enters the downstream bound; a new scalar domination metric risks being a repackaging or a standard spectral specialization.
- **Primary URL:** https://arxiv.org/abs/2505.22196

## FT11 — Cao et al. (COLT 2023)

- **Locator:** Assumption 2.1 and Theorem 2.2; CNN extension Theorem 3.2.
- **Assumptions/quantifiers:** separable linear classification, solvable uniform-margin equations, small initialization and step size, batch-normalized model.
- **Access:** labeled examples and full-batch gradients.
- **Conclusion/dependencies:** loss decays at sharp order `1/t`; margin discrepancy tends to zero at `exp(-Omega(log^2 t))`; CNN filters tend to patch-wise uniform margin.
- **Proof dependency:** exact BN dynamics and induction controlling weight/scale variables.
- **Limitation/residual relation:** the result is architecture- and regime-specific; extending to general nonlinear normalized networks would require a separate representation/dynamics bridge.
- **Primary URL:** https://proceedings.mlr.press/v195/cao23a.html

## FT12 — Schechtman and Schreuder (COLT 2025)

- **Locator:** Assumptions 1--2; Proposition 3; Theorem 5.
- **Assumptions/quantifiers:** exponential/logistic loss; locally Lipschitz semialgebraic positively homogeneous predictors; stochastic subgradient dynamics; late-stage event of positive normalized margin.
- **Access:** stochastic subgradients and labeled training examples.
- **Conclusion/dependencies:** norm diverges logarithmically, loss vanishes, and normalized iterates converge to the critical set of normalized margin.
- **Proof dependency:** stochastic approximation to a conservative differential inclusion.
- **Limitation/residual relation:** it assumes entry into the positive-margin late stage and gives critical-set rather than unique-solution selection; closing both is not one routine bridge.
- **Primary URL:** https://proceedings.mlr.press/v291/schechtman25a.html

## FT13 — Li, Wang, and Yu (NeurIPS 2022; theorem ancestor)

- **Locator:** Theorems 1.2/5.5 and 4.4; Assumption 2.1.
- **Assumptions/quantifiers:** scale-invariant stochastic loss; connected compact analytic minimizer manifold; initialization in a neighborhood; nondegenerate tangential noise; joint small-step/weight-decay limit.
- **Access:** stochastic gradients and weight decay.
- **Conclusion/dependencies:** rescaled SGD+weight-decay converges to a limiting diffusion and then a unique equilibrium, at the stated `~1/(eta lambda)` time scale.
- **Proof dependency:** Katzenberger-process/SDE reduction plus diffusion mixing.
- **Limitation/residual relation:** local manifold entry and applicability to realistic non-manifold losses remain separate nonstandard obligations.
- **Primary URL:** https://papers.nips.cc/paper_files/paper/2022/hash/3c215225324f9988858602dc92219615-Abstract-Conference.html

## FT14 — Chandrasekaran et al. (NeurIPS 2024)

- **Locator:** Theorems 3.1, 4.2, and 5.1; Section 2 TDS definition.
- **Assumptions/quantifiers:** labeled train samples, unlabeled test samples, a concept class and fixed training marginal; class-specific sandwiching/localization assumptions. Acceptance must occur when marginals match; accepted outputs have target-error guarantees.
- **Access:** labeled source and unlabeled target data; no target labels.
- **Conclusion/dependencies:** efficient localized discrepancy tests yield near-optimal and universal TDS learners for several classes; testing can be fully polynomial.
- **Proof dependency:** train-time localization plus test-time discrepancy certification.
- **Limitation/residual relation:** the framework may reject and makes no beneficial-adaptation claim. It shows that a valid safety theorem needs more structure than a one-dimensional entropy statistic.
- **Primary URL:** https://proceedings.neurips.cc/paper_files/paper/2024/file/f8238b414fce7d91fedb896253545300-Paper-Conference.pdf

## FT15 — Bar, Shaer, and Romano (NeurIPS 2024)

- **Locator:** Section 3; Appendix Theorem 1; limitation/future-work discussion.
- **Assumptions/quantifiers:** unlabeled source holdout to estimate entropy CDF; streaming unlabeled target predictions; bounded betting variables.
- **Access:** model probabilities/entropies and unlabeled source/target examples.
- **Conclusion/dependencies:** martingale monitoring controls false alarms under no entropy-distribution shift; scale-free online gradient descent obtains sqrt-time betting regret. Target-accuracy improvements are empirical.
- **Proof dependency:** betting martingales, Ville's inequality, online regret, and one-dimensional entropy optimal transport.
- **Limitation/residual relation:** the paper explicitly leaves a theorem for when entropy matching beats entropy minimization; label shift can trigger unnecessary adaptation. This is the source of R4-C03 and also its sharpest identifiability risk.
- **Primary URL:** https://arxiv.org/abs/2408.07511
