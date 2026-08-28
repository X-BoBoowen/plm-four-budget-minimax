# ALS-CORE-K0 assumption audit

| Assumption | Used where | Source-native? | Removable in this kernel? | Meaning risk |
|---|---|---|---|---|
| third-order asymmetric CP tensor | all formulas and source comparison | yes | no | none |
| exact rank-`r`, no noise | objective/core closure | yes, Open Problem 2 exact case | robust noisy lift not attempted | limits robustness but preserves central optimization question |
| independent normalized Gaussian factors | primary distribution and Gram concentration | explicitly permitted random-factor subcase; normalization is a fixed specialization | general smoothed model needs transfer | lower generality than COLT's broad question, but still a native stated subcase |
| equal unit component weights | diagonal target `D` and diagnostics | natural random subcase, not required by broad source | unequal weights alter basin/competition and are not removed | may suppress a known ALS failure mode; charged openly |
| `n>=r^3` | makes true Grams close to identity and `r<<n` explicit | source permits `r<<n`; exponent is K0 proof convenience | no proof showed it is needed or sufficient | strong undercomplete regime; a positive theorem would be narrower but meaningful |
| full dense tensor access | TensorLy/source ALS call | yes | factorized validator is only algebraic acceleration | polynomial in `n`; no hidden factor oracle for learner |
| true factors known to validator | exact MTTKRP/loss/coverage computation | no learner access; simulation-only | explicit tensor path verified on tiny cases | cannot enter proposed learner/theorem |
| TensorLy 0.9.0 sequential mode order | all dynamics | exact source experiment | no | necessary identity control |
| i.i.d. `Uniform[0,1)` initialization | frozen implementation | exact TensorLy source call, but differs from NeurIPS theorem's Gaussian init | no | positive mean/scaling may materially affect dynamics; cannot claim Gaussian-init theorem |
| unique unregularized Gram solve | recurrence and singular gate | exact TensorLy code | no pseudoinverse allowed | excludes the source parallel theorem and may fail at/above `r^2` |
| fixed-budget `tol=0` | observes all proposed theorem sweeps | public TensorLy option; source experiment used `1e-8` change tolerance | stopping-only choice | does not alter iterates before source stop; default-stop counterfactual is reported |
| `k<r^2` positive window | keeps unique core pair Gram possible and target subquadratic | aligned with open problem | no | necessary for question; not a hidden strength |
| all path Grams nonsingular | every exact recurrence step | must be proved by any positive theorem | unresolved | major load-bearing obligation, not assumed as conclusion |
| true-Gram conditioning event | proposed orthogonal perturbation route | high probability under primary model | concentration likely standard, constants not proved here | small `H-I` alone is insufficient due inverse sensitivity |
| orthogonal diagonal proxy | exact pair geometry/support faces | proxy only | transfer unresolved | cannot receive source-problem credit |
| `delta>=r^-3` | keeps frozen width/polynomial target explicit | K0 restriction | potentially removable | narrows very-high-confidence regime, not central |
| exact real arithmetic in algebra | identities | standard | finite-precision runtime needs conditioning | simulation is double precision and separately labeled |

## Audit verdict

No forbidden algorithmic assumption was silently added. The largest scientific costs are the random undercomplete specialization, equal weights, and the gap between TensorLy's uniform initialization and the NeurIPS theorem's Gaussian initialization. The fatal unresolved assumption is pathwise invertibility/conditioning of dependent pair Grams; treating it as automatic would make the positive result circular.
