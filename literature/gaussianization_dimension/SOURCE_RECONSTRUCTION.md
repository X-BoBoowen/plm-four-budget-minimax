# CFP-1 source reconstruction: practical Gaussianization versus intrinsic dimension

Status: source reconstruction completed before formulation freeze  
Scope: the implemented Gaussian regularizer and the nearest primary-source theorem lineages  
Scientific-credit rule: reconstruction and collision evidence only; no novelty claim

## 1. Reconstructed practical object

The practical object is SIGReg in LeJEPA, not an exact multivariate Gaussianity oracle. For a batch of encoder outputs
\(z_i=h(x_i)\in\mathbb R^m\), the implementation samples \(M\) Gaussian vectors and normalizes each to the unit sphere. The directions are synchronized across workers and freshly resampled at each optimization step. For the default code, \(M=256\). The paper also studies other projection counts.

For each direction \(u_j\), it compares the empirical characteristic function of the projected batch with the standard-normal characteristic function on the fixed grid

\[
  t_\ell\in\operatorname{linspace}(-5,5,17),\qquad
  \varphi_\gamma(t_\ell)=e^{-t_\ell^2/2}.
\]

Writing \(q_\ell\) for the trapezoidal quadrature weights, the normalized batch statistic corresponding to the code is

\[
\widehat R_{N,M,Q}(h)
=\frac1M\sum_{j=1}^{M}\sum_{\ell=1}^{17}
q_\ell e^{-t_\ell^2/2}
\left|
\frac1N\sum_{i=1}^{N}e^{it_\ell u_j^\top h(x_i)}
-e^{-t_\ell^2/2}
\right|^2.
\]

The implementation multiplies this normalized expression by the global batch size \(N\). That scalar matters when comparing optimization weights across batch sizes; it does not change the zero set at fixed \(N\).

The practical loss therefore has four finite resources that must not be silently replaced by a population oracle:

1. a minibatch of size \(N\);
2. \(M\) random directions per optimization step;
3. a fixed 17-point frequency grid and numerical quadrature;
4. stochastic resampling over optimization time.

The continuous Epps--Pulley population integral along one projection is exactly a Gaussian-kernel MMD in one dimension. KerJEPA further identifies the sphere-averaged population objective with an MMD using a dimension-dependent Kummer kernel. These identities do not make the implemented finite-\(N\), finite-\(M\), finite-grid training statistic an exact joint-normality test.

## 2. Access and adaptation

At a single step, newly sampled directions are independent of the representation produced before that step. Across training, the final representation is adapted to all previous batches and directions. A valid phase-transition theorem must therefore state whether it concerns:

- a fixed law independent of the direction draw;
- a representation chosen after a fixed direction set is revealed;
- an online sequence adapted to past, but not current, directions; or
- a fully adaptive direction-selection procedure.

These are different statistical experiments. In particular, if a fixed set of at most \(n\) directions is revealed before selecting a rank-\(n\) Gaussian representation, elementary linear algebra lets the representation include their span and match those projected Gaussian laws exactly. Conversely, for a fixed moment-determinate non-Gaussian law independent of a genuinely random direction, sharp Cramér--Wold results imply that exact equality on even one random direction fails almost surely. Approximate finite-sample blindness is the nontrivial regime; exact finite-direction blindness cannot be stated without the order of quantifiers.

## 3. What the source papers actually establish

### LeJEPA

LeJEPA introduces the practical SIGReg loss above and supplies a population directional-interpolation analysis under smooth-density/Sobolev assumptions. The resulting directional discretization rate depends on the ambient representation dimension. The assumption excludes many singular low-intrinsic-dimensional laws, so it is not a theorem that the practical statistic detects or fails to detect every \(n\)-dimensional representation in \(\mathbb R^m\). The paper's resampling advantage is algorithmic motivation and empirical evidence, not an end-to-end adaptive detection theorem.

### KerJEPA

KerJEPA proves the one-dimensional Epps--Pulley/Gaussian-kernel-MMD identity, derives the Kummer-kernel representation of the population sphere average, and separates finite-slice error from finite-batch error. It exposes an \(M^{-1/2}\)-type Monte Carlo term and an \(O(N^{-1})\) V-statistic bias. It does not give a sharp intrinsic-dimension threshold for the LeJEPA training procedure.

### World-model analysis

The population/global-optimum analysis in *When Does LeJEPA Learn a World Model?* assumes exact Gaussian targets and matched dimensions. It explicitly leaves dimension mismatch, finite samples, and optimization outside its theorem. XOP-001 attempted a stronger exact-map line and is now closed after its foundational kernel failed; it supplies no survivor or positive scientific credit to CFP-1.

### Adjacent 2026 regularizers

- UR-JEPA replaces joint Gaussianization with a rectifiability-oriented objective. Its experiments show that near-Gaussian coordinate marginals can coexist with low effective rank, but it gives no finite-sample intrinsic-dimension detection theorem.
- VISReg separates scale from shape and uses random-direction empirical sliced-\(W_2\) quantile matching. Its projection-count findings are empirical rather than a sharp \((n,m,N,M)\) boundary.
- Rectified LpJEPA uses sliced Wasserstein matching to a rectified generalized Gaussian family, not the same target.
- Radial-VCReg matches covariance and radial behavior; its own counterexamples show that those constraints do not characterize joint Gaussianity.
- Weak-SIGReg is a covariance sketch, not a full Gaussianity regularizer.
- Isotropic-Gaussian RL and temporally centered SIGReg reuse or relocate SIGReg, but do not prove the desired intrinsic-dimension phase transition.

## 4. Nearest classical and modern theorem lineages

### Exact projection identification

Cramér--Wold and its sharp variants show that sufficiently rich projection agreement identifies a distribution. Cuesta-Albertos, Fraiman, and Ransford prove a sharp random-direction form under moment determinacy. Shao and Zhou show, under density assumptions, that exact normal directions of a nonnormal distribution have spherical measure zero. These theorems are fatal to an order-of-quantifiers claim that a fixed regular non-Gaussian law is *exactly* invisible to a random population projection with positive probability.

### Approximate Gaussianity of most projections

Diaconis--Freedman and Meckes prove that most low-dimensional projections of many high-dimensional point clouds or probability laws are approximately Gaussian under explicit geometric conditions. Meckes gives nonasymptotic tail bounds and an exponential lower bound on the waiting time for a visibly non-Gaussian direction in a finite-cloud setting. A later measure-theoretic Dvoretzky theorem identifies a near-logarithmic projection-dimension scale under its assumptions. These are direct ancestors of any finite-projection-blindness theorem.

### Sliced discrepancies and Monte Carlo projections

Work on sliced Wasserstein distances gives concentration of random projections, consistency and central-limit results for empirical sliced objectives, and finite-Monte-Carlo approximation theory. These sources already separate sampling error from projection-integration error. A CFP-1 theorem must add an intrinsic-dimension and native-training consequence, not merely restate Monte Carlo convergence.

### MMD learning

MMD-based generative-learning theory supplies generic empirical generalization controls. KerJEPA makes this lineage directly applicable to the continuous SIGReg population object. A candidate that only combines an MMD generalization bound with an \(M^{-1/2}\) projection term is a standard specialization, not a new phase-transition program.

## 5. Reconstruction verdict

The scientifically faithful target is not “does Gaussian regularization know dimension?” in the abstract. It is whether the **actual finite-batch, finite-direction, finite-frequency, resampled statistic**, under a stated adaptation model and a stated representation class, has a sharp ability or inability to exclude low-intrinsic-dimensional geometry.

Three logically distinct formulations remain admissible for freezing:

- distribution-level approximate projection blindness;
- regularity-constrained population approximation by dimension-deficient maps;
- a practical sample/projection/training-resource boundary.

They are not yet survivors. The sharp Cramér--Wold, projection-pursuit, sliced-discrepancy, MMD, LeJEPA, and KerJEPA lineages must be applied before any eligibility decision.

## Primary sources used

See `SOURCE_LEDGER.md` for stable identifiers, access links, and the precise role of each source. The reconstruction relies only on primary papers and the authors' algorithm specification.

## Algorithmic-source detail records

The following records make the reconstruction fields explicit. `Q` denotes the verified LeJEPA grid and weights used in the formula in Section 1. A field marked `UNVERIFIED` is not used to define or advance a CFP-1 candidate.

### LeJEPA / SIGReg

- **Identity:** Randall Balestriero and Yann LeCun, *LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics*, 2025, arXiv:2511.08544, current arXiv HTML inspected; https://arxiv.org/html/2511.08544.
- **Exact target:** the normalized statistic is \(\widehat R_{N,M,Q}\) in Section 1; the code multiplies it by global \(N\) and the training objective combines prediction/invariance with this representation regularizer.
- **Gaussianity type:** sliced one-dimensional characteristic-function matching; joint Gaussianity is the population all-direction interpretation, not a finite-batch observation.
- **Directions / count:** normalized Gaussian vectors, hence uniform on \(S^{m-1}\); synchronized and resampled every step; default code \(M=256\), with paper ablations at other counts.
- **Population or empirical / sampling / optimization:** empirical V-statistic from the current distributed minibatch, 17 deterministic frequencies, trapezoidal quadrature; differentiated as a training penalty.
- **Proved:** population structural claims and a smooth-density/Sobolev directional interpolation bound with ambient-dimension dependence.
- **Not proved:** a sharp intrinsic-dimension detection threshold for singular outputs; a finite-\((N,M)\) end-to-end training theorem; adaptive optimization guarantees.
- **Dimension mismatch:** directly motivates CFP-1, but the proved smooth-density route does not cover the frozen singular/rectifiable alternatives.
- **Locus:** §§4.2.3–4.3, Algorithm 1, §5.1, Appendix B.10, B.12, B.13; implementation block containing `num_slices`, `linspace(-5,5,17)`, column normalization, all-reduce and trapezoid integration.

### KerJEPA

- **Identity:** Eric Zimmermann, Harley Wiltzer, Justin Szeto, David Alvarez-Melis and Lester Mackey, *KerJEPA: Kernel Discrepancies for Euclidean Self-Supervised Learning*, 2025, arXiv:2512.19605; https://arxiv.org/html/2512.19605.
- **Exact target:** for one direction, the continuous Epps--Pulley integral equals \(\operatorname{MMD}_{k_G}^2(P_u,\gamma_1)\); averaging uniform directions yields \(\operatorname{MMD}_{\kappa_m}^2(P,\gamma_m)\) with \(\kappa_m(x,y)={}_1F_1(1/2;m/2;-\gamma\|x-y\|^2)\), using the paper's kernel-scale convention.
- **Gaussianity type:** sliced-to-joint population kernel discrepancy; finite slices are a Monte Carlo approximation.
- **Directions / count:** uniform-sphere Monte Carlo slices; \(M\) enters as an estimator resource.
- **Population or empirical / sampling / optimization:** population MMD identities plus V/U-statistic finite-batch estimators used as regularizers.
- **Proved:** the EP/MMD and Kummer-kernel identities, exact estimators, \(O(N^{-1})\) V-statistic bias anatomy and finite-slice Monte Carlo error.
- **Not proved:** a sharp low-intrinsic-dimension population margin, a native LeJEPA 17-grid equivalence, or optimization-adaptive detection.
- **Dimension mismatch:** its kernel identity makes generic MMD theory adjacent, but does not resolve the low-dimensional map infimum.
- **Locus:** §§3.2.1, 3.4–3.5, 4.1 and Appendices C/E, including Proposition 1 and the finite-slice error equation.

### When Does LeJEPA Learn a World Model?

- **Identity:** David Klindt, Yann LeCun and Randall Balestriero, *When Does LeJEPA Learn a World Model?*, arXiv:2605.26379v1, 2026; https://arxiv.org/html/2605.26379.
- **Exact target:** the population theorem imposes the exact aggregated Gaussian condition \(h_\#P=\gamma_d\) together with the predictive objective in a matched latent/representation dimension; practical experiments use SIGReg rather than an exact-law oracle.
- **Gaussianity type:** exact joint population constraint in theory; sliced empirical proxy in experiments.
- **Directions / count:** not a finite-projection resource in the population theorem; practical SIGReg inherits LeJEPA sampling.
- **Population or empirical / sampling / optimization:** population/global optimum theorem; empirical optimization is experimental.
- **Proved:** a world-model characterization under the paper's matched-dimension and population assumptions.
- **Not proved:** wrong-dimension behavior, finite samples, or optimization, explicitly listed as limitations.
- **Dimension mismatch:** directly identifies the gap but does not answer it.
- **Locus:** theorem setting and limitation discussion, especially the statements around §§4–5 and the explicit limitations at the end of the theory section.

### UR-JEPA

- **Identity:** Triet M. Le, *UR-JEPA: Uniform Rectifiability as a Regularizer for Joint-Embedding Predictive Architectures*, arXiv:2606.01443v1, 2026; https://arxiv.org/html/2606.01443.
- **Exact target:** the paper contrasts SIGReg's empirical average of univariate projected Gaussianity statistics with a Gaussian-kernel local-density/Carleson geometric regularizer and combines the latter with the predictive objective. The exact implementation-level normalization of the full combined CGLT loss is `UNVERIFIED` here and is not used in a candidate.
- **Gaussianity type:** SIGReg comparator is sliced; UR-JEPA's new target is rectifiability/geometric rather than Gaussianity.
- **Directions / count:** the SIGReg baseline uses random projections; the proposed kernel-geometric loss does not rely on the same finite-slice experiment.
- **Population or empirical / sampling / optimization:** empirical minibatch objectives and experiments.
- **Proved:** theoretical geometric motivation and properties stated for the rectifiability objective.
- **Not proved:** finite-sample intrinsic-dimension detection/sample complexity for SIGReg or the new objective.
- **Dimension mismatch:** empirical low-rank outputs with near-Gaussian coordinate marginals supply a concrete motivation, not a certificate for full random-slice blindness.
- **Locus:** §§2.3–3, §5 and §7.

### VISReg

- **Identity:** Haiyu Wu, Randall Balestriero and Morgan Levine, *VISReg: Variance-Invariance-Sketching Regularization for JEPA Training*, arXiv:2606.02572, 2026; https://arxiv.org/html/2606.02572.
- **Exact target:** \(L_{\rm var}=m^{-1}\sum_j(1-\sigma_j)^2\); after coordinate standardization, \(L_{\rm shape}=K^{-1}\sum_{k=1}^K\|\operatorname{sort}(\widetilde Z w_k)-q_N\|_2^2\), an empirical sliced-\(W_2\) quantile loss; the paper combines invariance, variance and shape terms.
- **Gaussianity type:** moment scale plus sliced distributional shape.
- **Directions / count:** random projection directions; \(K\) is an explicit compute resource and is varied empirically.
- **Population or empirical / sampling / optimization:** empirical batch quantiles; optimized during JEPA training.
- **Proved:** algorithmic decomposition and complexity claims for the estimator.
- **Not proved:** a matching intrinsic-dimension versus \((N,K)\) detection boundary.
- **Dimension mismatch:** empirical low-rank stress tests are relevant, but do not establish the CFP theorem.
- **Locus:** objective derivation and equations for variance/shape/full loss in §§3–4.

### Rectified LpJEPA

- **Identity:** Yilun Kuang, Yash Dagade, Tim G. J. Rudner, Randall Balestriero and Yann LeCun, *Rectified LpJEPA: Joint-Embedding Predictive Architectures with Sparse and Maximum-Entropy Representations*, arXiv:2602.01456, 2026; https://arxiv.org/abs/2602.01456.
- **Exact target:** empirical two-sample sliced-\(W_p\) matching of representation projections to a rectified generalized Gaussian reference, combined with the predictive objective.
- **Gaussianity type:** sliced matching to a rectified generalized-Gaussian family, not joint standard-Gaussian matching.
- **Directions / count:** random unit directions; the reported experiments use 8192 projections per iteration.
- **Population or empirical / sampling / optimization:** finite batches and sampled target/reference observations; training penalty.
- **Proved:** maximum-entropy characterization of the target family under the paper's constraints and representation properties.
- **Not proved:** a SIGReg intrinsic-dimension detection phase transition.
- **Dimension mismatch:** adjacent projection-resource evidence only; metric and target are different.
- **Locus:** method/objective section and experiment configuration for RDMReg projection count.

### Radial-VCReg

- **Identity:** Yilun Kuang, Yash Dagade, Deep Chakraborty, Erik Learned-Miller, Randall Balestriero, Tim G. J. Rudner and Yann LeCun, *Radial-VCReg: More Informative Representation Learning Through Radial Gaussianization*, arXiv:2602.14272, 2026; https://arxiv.org/html/2602.14272.
- **Exact target:** \(L=L_{\rm VCReg}+\lambda L_{\rm radial}\), where the radial term matches \(\|z\|\) to the \(\chi_m\) law (KL in the main implementation, with a Wasserstein alternative discussed).
- **Gaussianity type:** covariance/moment plus radial; not full joint or sliced characteristic-function matching.
- **Directions / count:** no finite random-direction Gaussianity test in the radial term.
- **Population or empirical / sampling / optimization:** empirical moments and empirical radial distribution; optimized as a training regularizer.
- **Proved:** a broader normalization effect than covariance-only regularization under the paper's setting.
- **Not proved:** joint Gaussian characterization; the paper supplies non-Gaussian “sunshine” minimizers/counterexamples.
- **Dimension mismatch:** shows why moment-plus-radius cannot be treated as a dimension detector.
- **Locus:** §§2, 8.1 and 9.1.

### Weak-SIGReg

- **Identity:** Habibullah Akbar, *Weak-SIGReg: Covariance Regularization for Stable Deep Learning*, arXiv:2603.05924, 2026; https://arxiv.org/html/2603.05924.
- **Exact target:** for a Gaussian sketch \(S\) scaled by \(1/\sqrt C\), center the sketched features, form their empirical covariance, and minimize its squared Frobenius discrepancy from identity.
- **Gaussianity type:** second moment/covariance only.
- **Directions / count:** a random Gaussian sketch of dimension \(k\); it is not a set of Epps--Pulley tests.
- **Population or empirical / sampling / optimization:** empirical batch covariance; training stabilizer.
- **Proved:** no joint-normality or dimension-detection theorem used here.
- **Not proved:** exclusion of higher-order non-Gaussian or dimension-deficient representations.
- **Dimension mismatch:** a rank/covariance baseline only.
- **Locus:** §2.2 and the algorithm pseudocode.

### Stable deep RL via isotropic Gaussian representations

- **Identity:** Ali Saheb, Johan Obando-Ceron, Aaron Courville, Pouya Bashivan and Pablo Samuel Castro, *Stable Deep Reinforcement Learning via Isotropic Gaussian Representations*, arXiv:2602.19373, 2026; https://arxiv.org/html/2602.19373.
- **Exact target:** reuses the empirical SIGReg characteristic-function loss with the paper's RL representation objective.
- **Gaussianity type:** sliced characteristic-function matching.
- **Directions / count:** resampled directions; the reported setting uses 16 projections, 8 frequency samples and maximum frequency 5.
- **Population or empirical / sampling / optimization:** replay/training minibatch estimator, optimized jointly with the RL loss.
- **Proved:** linear-readout stability/entropy motivations under stated assumptions.
- **Not proved:** intrinsic-dimension detection by the finite SIGReg penalty.
- **Dimension mismatch:** demonstrates that very small \(M\) is used in a native deployment, increasing practical relevance of CFP-1 without proving blindness.
- **Locus:** §3.4 and the hyperparameter table.

### Temporally centered SIGReg

- **Identity:** Chang Liu, Fei Suo, Yanzhou Jin, Yusuke Iwasawa, Yutaka Matsuo and Yaonan Zhu, *Temporally Centered SIGReg Improves Multi-Task LeWorldModel Learning: From Analysis to Method*, arXiv:2607.26924, 2026; https://arxiv.org/html/2607.26924.
- **Exact target:** baseline \(L_{\rm pred}+\lambda\operatorname{SIGReg}(Z)\); proposed form \(L_{\rm pred}+\lambda\operatorname{SIGReg}(r_t)\) with \(r_t=z_t-\bar z_t\) as the temporally centered residual defined by the paper.
- **Gaussianity type:** the same sliced SIGReg statistic, relocated from the latent marginal to residuals.
- **Directions / count:** inherits SIGReg's random projection scheme; no adaptive dimension-test oracle.
- **Population or empirical / sampling / optimization:** empirical training objective in a multi-task world-model setting.
- **Proved:** no sharp finite-resource dimension theorem used here; the paper analyzes and empirically demonstrates cluster-separation effects.
- **Not proved:** CFP-1A/B/C target theorems.
- **Dimension mismatch:** shows that the object being Gaussianized changes the ML meaning of a small penalty.
- **Locus:** §3.2 and equations 12–15.
