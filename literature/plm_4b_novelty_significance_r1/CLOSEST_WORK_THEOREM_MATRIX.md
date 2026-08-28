# Closest-work theorem matrix

| Source theorem | Native input/access | Risk/loss and quantifiers | Conclusion | Exact relation to Candidate-C2 | Collision verdict |
|---|---|---|---|---|---|
| Gu 2025, Theorem 1 and open paragraph | Two black-box classes in `H_n`, four fixed budgets; outer class supremum and class-tailored estimator | `2n`, expected squared loss, uniform-cube bounded PLM, residual variance lower bound | Lower `q+[a+s^2][b+t^2]`; upper `q+[a+s][b+t]`; asks for match | Direct problem ancestor. Candidate changes loss/access/variance field and claims a match | No collision; exact open problem only partially covered by Candidate's narrower version |
| Gu--Yin--Cai--Fan 2026, Theorem A.1 | Two tailored black-box models, known approximation/stochastic budgets; bounded constant-variance PLM | Expected L1 outer minimax | Lower `q+AB+M`; upper is one-sided edited rate versus DML minimum | Directly inherits `q+AB+M` and much of the setting; `O/P` absent | Severe partial overlap, not a complete collision |
| Gu 2026 TAME, Algorithm 1 and Theorem 3.1 | Initial black-box fits plus a public reference class and transductive calibration | High-probability oracle inequalities | O/R one-sided editing bounds | Candidate upper mechanisms are TAME-derived | Upper-mechanism collision acknowledged; not a collision with the full matching theorem |
| Gu 2026 TAME, Corollary 3.2 | Two learners with known approximation/stochastic budgets | Asymptotic/high-probability, `delta_mu+delta_pi=o(1)` | `min{a(b+t)+(a+s)^2, b(a+s)+(b+t)^2}` plus negligible term | Constant-equivalent to Candidate's upper target through Candidate's deterministic budget algebra | Candidate may claim only measurable/global interface closure, not a new oriented upper rate |
| Gu 2026 TAME, Proposition 2.3 | One common learner/stochastic budget; sparse linear hard class | Expected L1 | Matching `q+a_mu a_pi+s^2` | Supports `AB/M` ancestry in a restricted common-budget regime | No `O/P`; no full collision |
| Jin--Syrgkanis 2026, general theorems | Fixed black-box nuisance estimates with aggregate L2 error neighborhoods | Minimax quantile/expected consequences across general linear functionals | Aggregate product and, in a general regime, squared-nuisance lower terms; matching DML | Broad lower-bound and asymmetric-perturbation ancestor | Different interface and rate object; conceptual but not theorem collision |
| Jin--Mackey--Syrgkanis 2025, Theorems 3.1--3.2 | Aggregate nuisance-error balls; binary or Gaussian treatment noise | Minimax quantile loss | DML lower barriers under specified noise | Same PLM coefficient family but no class approximation/stochastic split | No direct/routine collision |
| Balakrishnan--Kennedy--Wasserman | Fixed black-box estimates and aggregate neighborhoods | Functional-specific structure-agnostic minimax risks | First-order methods optimal for several functionals; fuzzy/product lower bounds | Framework and testing ancestor | No four-budget PLM characterization |
| DML 2018 | Estimated nuisances satisfying product-rate conditions | Asymptotic normality/valid inference | Orthogonal PLR estimator with second-order nuisance remainder | Benchmark upper principle only | No minimax lower or separate budget result |
| Foster--Syrgkanis 2023 | Generic nuisance and target learners under orthogonal loss | Nonasymptotic excess risk | Second-order nuisance impact | General orthogonal-learning upper ancestor | No collision |
| Liu--Mukherjee--Robins 2026, Theorem 0 | Fixed nuisance estimates and structure-agnostic neighborhoods | Asymptotic scaled MSE admissibility | DML inadmissible for selected quadratic functionals; ECC treated separately | Current forward work but different targets and conclusion | No collision |

## Algebraic comparison with TAME-2

Writing `x=a+s` and `y=b+t`, TAME-2's two-learner remainder is

`W = min{a y + x^2, b x + y^2}`.

Candidate-C2 does not discover this upper expression; it proves within its
field that `W` is within fixed constants of

`AB + M + O + P`.

Therefore the paper's claim survives only if its lower half establishes every
new summand.  S02 supplies `AB+M`; Candidate's irreducible burden is `O+P`.
