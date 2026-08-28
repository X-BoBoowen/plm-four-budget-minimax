# DIRECT-BOUNTY-B1 Theorem-Interface Matrix

This matrix is the cross-lineage audit. The three lineage files contain the
expanded evidence and page-level citations. “Mismatch” never means “similar
enough”; it identifies the exact field that prevents source resolution.

| # | Interface field | B1-OP01: official -> newest -> residual | B1-OP02: official -> newest -> residual | B1-OP03: official -> newest -> residual |
|---:|---|---|---|---|
| 1 | Learner/algorithm | Interactive JDP policy -> stochastic information-weighted policy or adversarial GLM policy -> adversarial dense-linear matching learner/impossibility | Any estimator plus tailored black boxes -> SADE/DML and lower theory -> full-budget matching procedure after loss is fixed | Adaptive entry-query learner -> LP support/resolving algorithm -> optimal adaptive fixed-confidence learner plus lower theorem |
| 2 | Observation/feedback | Action set/context then chosen reward -> same in submodels -> exact official feedback | `2n` i.i.d. `(X,T,Y)` -> same -> same | Queried noisy entry -> same flavor -> same exact 1-subgaussian model |
| 3 | Privacy/sampling | Context+reward `(epsilon,delta)`-JDP -> definitions match -> no relaxation | i.i.d.; no privacy -> same -> same | Adaptive samples, independent noise -> staged sampling -> general adaptive fixed confidence |
| 4 | Adversarial/stochastic quantifier | Adversarial context sets -> Chen/FLIPHAT stochastic; Sarmasarkar adversarial -> close adversarial rate | Sup classes/distributions, i.i.d. samples -> same minimax spirit -> same order | Arbitrary `A`, adaptive queries -> general upper but special matching cases -> general |
| 5 | Instance class | Dense bounded linear -> linear/GLM stochastic, GLM adversarial, sparse stochastic -> dense linear adversarial | Full PLM with both learnable classes -> main matching theorem makes propensity unrestricted; Appendix treats both -> full official family | General rectangular, possibly nonunique -> selected basic solution; ancestors restricted -> all games |
| 6 | Dimension/action/support | General `d,K`, no sparsity -> `d_A`, finite `K`, or sparse `s*` -> explicit `d,K` | General `d`, no sparsity -> sparse class only as lower witness -> general | General `n,m`, arbitrary support -> basis sizes / n-by-2 / `k=1` -> intrinsic support/geometry dependence |
| 7 | Target notion | Per-context best-action regret -> same -> same | Scalar `beta` -> same -> same | Standard epsilon-NE -> Euclidean-close/suboptimality-gap of expected output -> high-probability standard epsilon-NE |
| 8 | Performance metric | Expected cumulative pseudo-regret -> expected or high-prob regret -> expected minimax rate | Literal squared error Eq. (8) -> absolute error Eqs. (3.3)/(A.2) -> unresolved source convention | Samples to a realized valid output -> samples to bias/expected output -> fixed-confidence sample complexity |
| 9 | Accuracy/confidence | Privacy params plus expectation -> extra beta/zeta failures -> explicit conversion/accounting | Expected minimax risk -> high-prob oracle and expected absolute risk -> one exact convention | `(epsilon,delta)` separately -> notation/expectation mismatch -> probability `1-delta` |
| 10 | Upper dependence | `sqrt(T)` privacy correction in 2024 -> stochastic additive `1/epsilon`; adversarial still `sqrt(T/epsilon)` type -> decide T dependence | DML product -> min(SADE one-side rate, DML product) -> match full budgets | Generic `1/epsilon^2` -> instance upper in `m,sigma,sigma0,delta_gap,d*` -> optimal `H1,H2` upper |
| 11 | Lower dependence | `sqrt(dT log K)+d/(epsilon+delta)` -> unchanged and stochastic-valid -> match/strengthen | Product of squared-budget sums -> newer general/product lower and Appendix composite lower -> match same loss/full budgets | Desired general lower -> n-by-2/strict-PSNE lower only -> all-game same-model lower |
| 12 | Computation | Polynomial desirable -> recent algorithms polynomial -> preserve | Black-box/minimax access -> gradient descent-ascent feasible -> not decisive | Sample target, computation secondary -> LP plus mixed-integer parameter oracle -> separate sample and runtime claims |
| 13 | Observable/oracle quantities | Observed contexts/rewards only -> stochastic method learns distribution indirectly; adversarial method uses current sets -> no known distribution/future access | Tailored black boxes and budgets -> same -> no hidden nuisance truth | Unknown `A`; hardness may depend on it -> constants defined but some estimated by MIP -> adaptive intrinsic quantities, not free oracles |
| 14 | Uniqueness/nondegeneracy | None -> some recent special results add gap/margin/distribution conditions -> gap-free | Treatment residual variance lower bound -> current lower sometimes fixes conditional variance -> source-compatible statement required | None -> basic nonsingularity or unique/PSNE ancestors -> degenerate/nonunique included |
| 15 | Official requested result | Matching rate and free-JDP decision -> only subregions answered -> adversarial branch | Matching four-budget minimax rate -> one regime matched -> full source | `Theta(H1 log(1/delta)+H2)` -> upper analysis only -> necessity+sufficiency |
| 16 | Newest proved result | Chen stochastic optimal T exponent; Sarmasarkar adversarial feasibility | Gu Thm. 3.1 regime match; Appendix A.1 nonmatching full bracket; Jin lower theory | Jiang broad general-dimension instance upper | — |
| 17 | Exact residual gap | Adversarial privacy T-exponent and factors | Full two-nuisance bracket plus squared/absolute loss instability | Solution/confidence mismatch plus absent general characterization/lower | — |
| 18 | Scientific importance | High: whether privacy is free for worst-case arrivals | High intended question; source ambiguity blocks immediate intake | High but multi-breakthrough | — |

## Verdict vector

- `B1-OP01`: `PARTIALLY RESOLVED — SOURCE-EXACT RESIDUAL GAP EXISTS`.
- `B1-OP02`: `PARTIALLY RESOLVED — SOURCE-EXACT RESIDUAL GAP EXISTS`, but
  not formulation-eligible because the controlling loss convention is not
  source-stable.
- `B1-OP03`: `STILL OPEN — CURRENT RESULTS DO NOT REACH THE OFFICIAL TARGET`,
  but not allocation-eligible because the full target has at least three
  independent unresolved bridges.

Only B1-OP01 reaches the frozen survivor selector.
