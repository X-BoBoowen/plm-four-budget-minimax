# Public Claim Map

Prepared after the version audit and before the mathematical attack was frozen. Claim labels refer to the PMLR 267 proceedings version, SHA-256 `CB630F3E6A4A3D8DE57EAD6E1F9ED79E2B38B100D9DF1A5557D0E9C3B5F0B4F2`.

| Node | Public claim | Printed inputs/quantifiers | Output | Audit status before attack |
|---|---|---|---|---|
| C0 | Abbe et al. simulation, quoted as KM Thm. 3.4 | bSGD in the stated batch/precision regime; every source `D_{f,rho}` | general SQ learner with `Tp` queries and tolerance `c/8`, additive `delta` | External, source-backed. |
| C1 | Blum et al. SQ-dimension lower bound, KM Thm. 3.6 | distribution-free SQ weak learner | `sq(F)` bounded by query/tolerance parameters | External classical dependency. |
| C2 | Sherstov Thm. 7.1, KM Thm. A.1 | finite sign matrix | product discrepancy and `sq(A)` polynomially related | External, source-backed. |
| C3 | KM Lemmas A.2--A.3 | product prior `mu x rho` | two-bit protocol/correlation at least polynomial in `1/sq(A)` | No defect identified in this kernel. |
| C4 | KM Eq. (6), oracle-aided `Predict` | `f,g~mu`, `x,z~rho`; prediction uses `f(x)` | positive average correlation/accuracy | Internally consistent as an oracle-aided statement in the hostile microcosm. |
| C5 | Oracle-removal paragraph leading to Eq. (7) | claims `g(x)f(x)` can be resampled as a Bernoulli independent of `z,g,f` | target-oracle-free randomized predictor with the same weak advantage | **Earliest load-bearing claim with complete finite semantics.** |
| C6 | Eq. (7) to Eq. (8) conditioned-prior uniformization | for every prior, an average good-string guarantee for that prior's predictor | high target probability for the original prior's predictor | Predictor silently changes under conditioning. Independent downstream gap. |
| C7 | fixed `rho` to simultaneous `forall rho` in Lemma A.4 conclusion | pointwise-in-`rho` derivation | one high-probability target set valid for all `rho` | No union/compactness/uniform construction supplied. Independent downstream gap. |
| C8 | Random Feature Lemma A.4 as printed | `Pr_f[forall rho exists mu_feat_rho ...]` | weak features | Literal existential may depend on `f`, hence is too weak/trivial; proof needs a shared target-independent sampler. |
| C9 | AdaBoost call, Thm. A.6 | a weak learner for each adaptively reweighted `rho_i` | target-specific strong combination | Standard boosting interface is source-backed. |
| C10 | KM Appendix A.3 shared-embedding step | successive samplers `mu_feat_{rho_i}` selected along target-dependent transcript | one distribution `E_mu` over `R^d` embeddings valid before `f,rho` | Shared-`E` construction not established. Independent downstream gap. |
| C11 | KM Thm. 4.1 | `F,mu` and `sq(F)` | `adc_{epsilon,delta}(mu) <= O(sq(F)^24.01)` | Depends on C5--C10. |
| C12 | KM Thm. 3.3 | distribution-free bSGD success | prior-average random-feature approximation | C0+C1+C11. |
| C13 | KM Cor. 3.7 | Thm. 4.1 plus a hard family | infinite `adc` versus `dc` separation | Depends on C11. |

## Version persistence

- C5--C13 are present with the same numbering and material quantifiers in arXiv v1 and the PMLR proceedings PDF.
- The abstract and conclusion continue to claim the C12 random-feature implication.
- No public revised theorem or erratum was located by the cutoff.

## Unique-target rationale

C5 is earlier than the tempting C6 conditioning gap and C10 boosting gap. It is necessary to manufacture a target-independent weak-feature sampler, has a finite probability-space meaning, and admits an exact finite preservation/failure certificate. Therefore the preregistered selection rule forbids selecting C6 or C10 instead.

