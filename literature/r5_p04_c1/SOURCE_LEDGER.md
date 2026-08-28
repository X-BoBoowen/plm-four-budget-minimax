# R5-P04-C1 Primary Full-Text Ledger

`FULLTEXT-VERIFIED` means the primary body and the stated formula/theorem were
inspected. It does not grant novelty or correctness beyond the cited result.

## Mathematical sources

| ID | Setting / factorization | Regularizer / constraints | Induced penalty or theorem | Zero/singular/rank/local-global fields | Relation to T1--T6 | Verdict |
|---|---|---|---|---|---|---|
| C1-S01 | collaborative matrix prediction, `X=UV^T` | sum/product Frobenius factor norms; unbounded width | Lemma 1: `||X||_*=min ||U||F||V||F=min (||U||F^2+||V||F^2)/2` | no singular weight; unrestricted rank; convex product | exact unweighted core of T3 reduction | STANDARD-COROLLARY |
| C1-S02 | matrix/multi-task learning | trace-norm regularization | trace norm is standard joint-task convex regularizer; representer theorem | no C1 scope weight or simplex | T1 unrelated; confirms T3 product problem is routine multi-task regression | STANDARD-COROLLARY |
| C1-S03 | nonuniform matrix completion | weighted trace norm; row/column sampling weights | repeats exact factor variational Eq. 4 and introduces weighted trace norm | sampling weights; no singular quotient theorem; unrestricted width | confirms weighting a trace norm is established, though weight semantics differ | STANDARD-COROLLARY |
| C1-S04 | structured factorization `X=AZ^T` | projective tensor/decomposition norm; structured factor gauges | Def. 2 gives factor infimum; Euclidean factors reduce to nuclear norm; local/global conditions | admits nonnegativity through gauges; width may matter | closest general language for simplex/support residual | STANDARD-COROLLARY |
| C1-S05 | nuclear-norm least-squares regression | `loss+lambda||W||_*` | dual/KKT; zero solution for `lambda>=||X^T Y||_2` | full convex/global; rank-free | direct unweighted zero-threshold ancestor of T3 | DIRECT MECHANISM |
| C1-S06 | quadratic loss plus atomic norm/gauge | rank-one atoms, group/latent trace atoms | polar is support over atoms; non-symmetric sets yield gauges | general convex/global; no C1 finite factor path | makes support/polar/KKT language standard | STANDARD-COROLLARY |
| C1-S07 | output-kernel and multivariate regression | rank-constrained nuclear norm | Lemma 6; linear kernel reduces to rank-constrained nuclear regression and RRR | explicitly tracks factor width `p`; global convex product with rank constraint | directly covers the expert-count/rank audit pattern | STANDARD-COROLLARY |
| C1-S08 | trace-norm square-loss estimation | nuclear penalty | necessary/sufficient rank-consistency conditions | statistical asymptotics; no scope/simplex | establishes mature square-loss trace-norm theory | MATERIALLY-DISTINCT target, standard ancestry |
| C1-S09 | matrix sensing/completion, factorized GD | `X=UU^T`/rectangular lift; implicit rather than explicit factor ridge | restricted-setting nuclear implicit bias | dynamics/local-to-global questions; no simplex | not a direct T3 theorem, but confirms shallow factor/nuclear bridge | STANDARD ANCESTRY |
| C1-S10 | deep linear/dropout regression | architecture-dependent factor regularizer | convex envelope is weighted squared nuclear norm; equalization and spectral thresholding | covariance weight, rank/equalization, global optima under a gap | very close induced-weighted-nuclear methodology, different penalty power | STANDARD ANCESTRY |
| C1-S11 | dictionary learning/NMF | nonnegative factors and norm constraints | biconvex constrained factorization; stationary algorithms | constraints alter factor geometry and optima | T5's “feasible set changes path” is not surprising here | STANDARD ANCESTRY |
| C1-S12 | matrix completion `AB` | implicit factorization, observation-connectivity constraints | connectivity changes minimum-rank/nuclear bias and invariant manifolds | dynamics, rank, connected components | field-distinct from C1, but shows geometry beyond spectra is known to matter | MATERIALLY-DISTINCT |
| C1-S16 | Bayes-optimal constrained low-rank inference | priors/constraints on factors | state evolution, uniform fixed-point stability, first/second-order phase diagrams | large random limit; local/global free energy; rank/constraints | phase-transition ancestor with different access/driver/conclusion | MATERIALLY-DISTINCT |

## New MoE sources

| ID | Setting / access | Objective / constraints | Theorem | Relation to T1--T6 | Verdict |
|---|---|---|---|---|---|
| C1-S13 | sequential overparameterized linear-regression tasks, top-1 router | locality plus classic hard-soft auxiliary loss and GD | rounds-to-specialization/balance; forgetting/generalization | dynamics and native input differ; no Euclidean-scope weighted nuclear threshold | MATERIALLY-DISTINCT |
| C1-S14 | top-k sparse routing, expert dictionaries | posterior/prior matching, entropy and orthogonality | mutual-information interpretation, coherence barrier, greedy recovery | hard routing/combinatorial object; no F0 affine-soft population regression | MATERIALLY-DISTINCT |
| C1-S15 | statistical MoE with cosine/perturbed router | least-squares parameter estimation | regression/parameter/expert estimation rates | identifiability/statistics rather than balance multiplier phase | MATERIALLY-DISTINCT |

## Frozen F0 sources reused without new count

Qiu et al. 2025, Chen et al. 2026 phi-balancing, Dikkala et al. 2023,
Kang--Oh 1996, Wang--Hayou--Nalisnick 2026, and the seven other F0 sources
retain their existing ledger status. Chen et al. owns the native Euclidean
population potential; Dikkala et al. owns the linear-router/constant-expert
architecture ancestry; Kang--Oh owns MoE symmetry-breaking ancestry. None
states the exact C1 matrix reformulation, but this non-hit supplies zero
novelty credit.

