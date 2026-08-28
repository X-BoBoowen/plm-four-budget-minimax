# CFP-1 theorem-lineage map

Status: collision evidence, not novelty evidence  
Candidates: the simultaneously frozen CFP-1A/B/C cards only

## Lineage L1 — exact projection identification

| Primary theorem | Assumptions | Conclusion | CFP-1 consequence |
|---|---|---|---|
| Cramér–Wold (1936) | Borel probability laws on Euclidean space; agreement of all one-dimensional linear projections | The joint laws agree | Rules out treating all-direction identification as new; does not quantify finite approximate tests. |
| Cuesta-Albertos–Fraiman–Ransford (2007), sharp Cramér–Wold | One law is moment-determinate; projected equality holds on a direction set not contained in a projective hypersurface (including a random-direction formulation under a nondegenerate Gaussian measure on directions) | Equality on the qualifying set identifies the joint law | For a fixed moment-determinate non-Gaussian law independent of a continuous random direction, exact population invisibility is almost surely unavailable. Quantifier order is decisive for CFP-1A. |
| Shao–Zhou (2010), projected normality characterization | Multivariate law has a density; examine directions giving normal one-dimensional projections | A nonnormal law's exact normal directions form a spherical-null set | Independently blocks “fixed regular nonnormal law is exactly Gaussian on a positive-measure random-direction set.” |

## Lineage L2 — finite and approximate projection blindness

| Primary theorem | Assumptions | Conclusion | CFP-1 consequence |
|---|---|---|---|
| Diaconis–Freedman (1984), graphical projection pursuit | High-dimensional point cloud / empirical distribution with norm and near-orthogonality conditions | Most low-dimensional projections are approximately Gaussian | Supplies the central explanation behind CFP-1A's random finite-probe blindness. |
| Meckes (2009), quantitative graphical projection pursuit | Fixed finite point cloud in \(\mathbb R^d\), normalized average squared norm, bounded geometric parameter \(B\), random direction | Explicit bounded-Lipschitz tail bound; a corollary gives an exponentially large expected waiting time for a visibly non-Gaussian direction | Closest quantitative scaling and operational “how many probes?” theorem to CFP-1A. It lacks the exact LeJEPA grid and the frozen minimax intrinsic-dimension class. |
| Meckes (2012), measure-theoretic Dvoretzky theorem | High-dimensional measure with concentration/geometric controls | Most low-dimensional marginals are close to Gaussian up to a quantitative projection-dimension regime | Further establishes typical projected Gaussianity as a mature theorem lineage. |
| Nadjahi et al. (2021), fast sliced-Wasserstein approximation | High-dimensional distributions satisfying moment/concentration conditions; random projections | Nonasymptotic Gaussian-projection approximation controls sliced-Wasserstein computation | Adjacent to finite-probe scaling and algorithmic projection budgets. |

## Lineage L3 — the actual SIGReg/KerJEPA object

| Primary theorem | Assumptions | Conclusion | CFP-1 consequence |
|---|---|---|---|
| Epps–Pulley (1983) | Univariate sample; empirical characteristic function with Gaussian weight | A normality-test statistic based on the integrated squared characteristic-function discrepancy | Historical source of each projected statistic. |
| LeJEPA (2025), §§4.2.3–4.3 and Algorithm 1 | Batch embeddings, uniform-sphere random directions, fixed frequencies; smooth-density/Sobolev assumptions for the interpolation theorem | Defines resampled SIGReg; bounds directional discretization/interpolation under stated regularity | Fixes the native observable. The theorem does not cover arbitrary singular low-dimensional output laws or end-to-end adaptive detection. |
| KerJEPA (2025), Proposition 1 and finite-slice analysis | Population univariate laws / sphere average; bounded-kernel estimators | EP equals Gaussian-kernel MMD; sphere average is a Kummer-kernel MMD; finite batch has V-statistic bias and finite slices give Monte Carlo error | Makes generic kernel and finite-slice concentration directly applicable to CFP-1C. Does not supply an intrinsic-dimension population margin. |

## Lineage L4 — empirical sliced discrepancies

| Primary theorem | Assumptions | Conclusion | CFP-1 consequence |
|---|---|---|---|
| Nadjahi et al. (2020) | Parametric generative family, empirical sliced-Wasserstein objective, regularity/identifiability conditions | Consistency and asymptotic distribution of learned minimizers | Generic empirical sliced-learning ancestor; no SIGReg dimension margin. |
| Xu–Huang (2022) | Moment/empirical-process conditions for sliced and max-sliced \(W_1\) | Central-limit behavior including projection Monte Carlo | Covers generic sample/projection stochastic terms. |
| Xi–Niles-Weed (2022) | Probability laws satisfying stated moment conditions | Uniform distributional convergence of the sliced-Wasserstein process | Covers all-direction empirical fluctuation, not intrinsic-dimensional separation. |
| Tanguy–Flamary–Delon (2025) | Discrete sliced-Wasserstein losses and Monte Carlo directions | Finite-projection convergence, critical-point and approximation properties | Direct finite-M sliced-loss ancestor; not the native EP grid or dimension threshold. |
| Dziugaite–Roy–Ghahramani (2015) | Kernel MMD training of a generative network | Empirical MMD optimization and generalization analysis | Once KerJEPA supplies the kernel identity, generic empirical MMD control is no longer a new contribution by itself. |

## Lineage L5 — current Gaussian representation regularizers

| Primary work | Exact object | Established result | Unresolved relation to CFP-1 |
|---|---|---|---|
| *When Does LeJEPA Learn a World Model?* (2026) | Population JEPA with exact Gaussian target and matched dimensions | Global-optimum/world-model characterization in its setting | Explicitly does not resolve wrong dimension, finite samples, or optimization. |
| UR-JEPA (2026) | Gaussian-kernel local density / rectifiability objective | Alternative objective plus empirical low-rank versus marginal-Gaussian evidence | Motivates the practical phenomenon; no sharp detection theorem. |
| VISReg (2026) | Variance penalty plus random-direction empirical sliced-\(W_2\) quantile matching | Algorithm and empirical scaling/representation results | Adjacent practical objective; no matching intrinsic-dimension boundary. |
| Radial-VCReg / Weak-SIGReg / Rectified LpJEPA (2026) | Moment/radial, covariance-sketch, or alternate sliced target | Algorithms, empirical evidence, and in Radial-VCReg explicit noncharacterization examples | Confirms that “Gaussian regularizer” names do not imply the same statistic or theorem. |
| Temporally centered SIGReg (2026) | SIGReg applied to temporal residuals | Empirical/controlled diagnosis of cluster contraction | Relevant deployment change; no finite-resource dimension theorem. |

## Candidate-to-lineage dependence

| Candidate | Required nonstandard increment beyond lineage |
|---|---|
| CFP-1A | A native-grid minimax class and matching random/adaptive/disclosed-slate resource boundary that is not a repackaging of quantitative projection pursuit. |
| CFP-1B | A universal lower bound for the actual finite-frequency objective over all frozen Lipschitz maps, matched by a construction; moment and support arguments are insufficient. |
| CFP-1C | Both a source-backed intrinsic-dimension population margin and adaptation-aware uniform finite-resource control with a matching failure construction. |

The map identifies mature ancestors and exact missing implications. A missing implication is not presumed true or novel.
