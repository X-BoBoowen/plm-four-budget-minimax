# Round-7 Source-Supported Theorem-Tension Ledger

`Prospective form` is a taxonomy label, never a theorem statement.  Every row
uses the first fatal M0--M7 gate; later gates are not scored after closure.

| ID | Domain and exact source-supported tension | Shared-model/access audit | Prospective form | First fatal gate and disposition |
|---|---|---|---|---|
| R7-T01 | NeurIPS-2024 classifier(-free) guidance proves boundary concentration and off-support failure under score error, while ICLR-2026 source-guided flow matching targets a source-modified distribution with transport guarantees. | The former changes a score/vector field; the latter changes the source distribution and assumes a sampler. Targets and access differ. | explanation reversal | M1: `FALSE TENSION / ACCESS MISMATCH` |
| R7-T02 | Exact categorical in-context updates are limited for attention-only architectures, whereas MLP or multi-head constructions and trained MLP results realize richer updates. | Architecture, tokenization, exactness and training assumptions differ; no common quantifier supports a boundary claim. | sharp representation boundary | M1: `FALSE TENSION / ACCESS MISMATCH` |
| R7-T03 | Recent implicit-bias and feature-learning papers report optimizer-dependent regimes across nonhomogeneous and quadratic models. | Native optimization trajectory is clear, but the target is the forbidden optimizer-dependent scaling family. | dynamic boundary | M0: `HISTORICAL REOPENING` |
| R7-T04 | Block-sample MAC-Bayes expectation bounds can decay quickly; a high-probability analogue with comparable confidence dependence is tempting. | Same data blocks and posterior interface. | expectation/high-probability boundary | M6: `DIRECT COLLISION`; the ICLR-2026 paper already gives the decisive negative construction. |
| R7-T05 | Matching return distributions can require non-Markov policies, while risk-sensitive RL studies Markovizable objectives under other state augmentations. | The proposed residual would again ask for a universal minimal history/state representation. | sharp memory characterization | M0: `HISTORICAL REOPENING` (R2-G02 mechanism) |
| R7-T06 | Likelihood-ratio selective rules can improve covariate-shift risk, but the operational learner only observes finite source labels and target covariates. | The population density ratio/conditional risk used by the ideal rule is not available under the declared interface. | observability boundary | M2: `OBJECT INVALID / NONOBSERVABLE` |
| R7-T07 | Laplacian encodings appear to trade expressivity for perturbation stability. | Same graph and equivariance interface. | sharp characterization | M6: `DIRECT COLLISION`; ICLR-2024 constructs encodings proved stable and universally expressive for the relevant invariant functions. |
| R7-T08 | Approximate-DP PAC learning is characterized qualitatively by online learnability, but quantitative sample complexity can range between VC-type lower terms and generic class-size bounds. | Same finite concept-class and labeled-sample interface. | quantitative characterization | M4: `NONREPRESENTATIVE MICROCOSM`; no bounded or simply growing family can both support and refute the class-existence question without already constructing the decisive global sequence. |
| R7-G01 | Central learning--unlearning has an eluder-dimension lower bound, while star-number upper bounds are known only in the stronger ticketed model; whether central memory admits an eluder-controlled upper remains explicitly open. | Same finite class, initial dataset, exact realizability/ERM task, central state and arbitrary deletions. Ticketed results are comparison evidence, not silently imported access. | sharp central-memory characterization | M0--M7 survive; `MAP-SURVIVOR FOR FUTURE SYNTHESIS`. |
| R7-G02 | Unknown-distribution sequential abstention is known for all finite-VC classes against oblivious injections and for structured classes against adaptive injections; current work leaves the adaptive all-finite-VC boundary open, while a 2026 lower/upper neighbor supplies a VC-1 lower and certificate-based positive regimes. | Same clean-label stream, unknown clean marginal, adaptive injection channel, abstention feedback and combined-error target. | sharp positive/impossibility boundary | M0--M7 survive; `MAP-SURVIVOR FOR FUTURE SYNTHESIS`. |
| R7-T11 | Mixture allocation exhibits phase transitions in information/knapsack models, while learned Transformers show mixture-dependent ICL changes. | The information-allocation model does not contain learned representation or optimization. | phase-transition explanation | M5: `DOUBLE/MULTIPLE BREAKTHROUGH` |
| R7-T12 | Internal reasoning tokens can improve answers without a verifier, while environment interaction can dominate thinking on interactive tasks. | One spends internal compute; the other acquires new observations. Targets and information differ. | test-time-compute boundary | M1: `FALSE TENSION / ACCESS MISMATCH` |
| R7-T13 | Strategic learning is computationally hard in broad games yet efficient in structured auction/contract classes. | Payoff oracles, strategic response models and hypothesis classes differ. | statistical--computational boundary | M1: `FALSE TENSION / ACCESS MISMATCH` |
| R7-T14 | Approximate-DP online experts retain a logarithmic-factor gap between current upper and lower regret terms. | Same expert-feedback interface. | matching boundary | M3: `BELOW PAPER-THEOREM FLOOR`; the isolated residual is a logarithmic-factor improvement. |

## Source loci for the two complete gaps

### R7-G01

- Cherapanamjeri et al. (COLT 2025), Theorem 4.3: central-state lower
  bound of order `min{n, e(H)}` for realizability unlearning.
- Theorem 4.5: star-number upper in the stronger ticketed model; it does
  not supply a central scheme.
- Appendix D.3: version-space compression is necessary for the relevant
  central task; Appendix G gives the white-box reduction to ERM.
- Open Problem 1 asks whether finite eluder dimension yields a central scheme
  polynomial in eluder dimension and logarithmic ambient/data factors.

### R7-G02

- Goel et al. (NeurIPS 2023), main upper theorem: known clean marginal permits
  VC-controlled error; without that marginal, positive results are restricted
  to VC-dimension-one classes and rectangles.
- Yu--Blanchard (COLT 2026), main results: unknown marginal and oblivious
  adversary for general VC; adaptive adversary only under an additional finite
  reduction-type dimension.  Their conclusion explicitly asks for an
  adaptive-adversary guarantee for every finite-VC class.
- Edelman--Goel (arXiv:2602.20111), main lower and upper results: an
  `Omega(sqrt(T))` unknown-distribution lower already holds at VC dimension one;
  robust witnesses, inference dimension and certificate dimension give
  structured sublinear upper regimes.  This narrows but does not settle the
  all-finite-VC adaptive boundary.

## False-contradiction audit

Only R7-G01 and R7-G02 retain a common native interface across their source
sides.  R7-T01, T02, T12 and T13 are recorded precisely because their apparent
contradictions disappear after access, architecture, target or problem-class
alignment.  No tension receives credit merely because two abstracts use the
same noun.
