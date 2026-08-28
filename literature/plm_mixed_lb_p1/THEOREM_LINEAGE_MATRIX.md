# PLM-MIXED-LB-P1 Theorem-Lineage Matrix

## Frozen target row

P1 proves an expected-absolute-risk lower bound for the PLM coefficient in the
Gu--Yin--Cai--Fan Appendix A.1 experiment. The estimator receives `2n` tuples,
the two public class descriptions, and the four upper budgets. On
`(a,s;b,t)=(rho,0;0,rho)`, `rho=n^{-1/16}`, the target is
`m >= rho^2/512`.

## Field-level comparison

| Result | Statistical target/model | Loss | Nuisance input/access | Radius/budget semantics | Quantifier interface | Can it imply P1 without a new lemma? | Missing bridge or exact relation |
|---|---|---|---|---|---|---|---|
| Gu--Yin--Cai--Fan 2026, Thm. A.1 | Same PLM coefficient and same bounded model | Expected absolute | Same public class-tailored interface | Same four `H_n` upper budgets | Same `sup_F inf_est sup_P` | **No** for the lower | It is the controlling source. Its lower specializes below `rho^2`; its upper gives the matching order. |
| Gu 2026 TAME, Prop. 2.3 | PLM with one shared sparse class | Expected absolute | Learner has one shared class | One shared approximation/stochastic radius | Shared-class minimax | **No** | The outcome and propensity sides share the stochastic class. Realizing a rich propensity class also makes the outcome stochastic radius positive, so the exact zero outcome-stochastic coordinate is unavailable. |
| Gu 2026 TAME, Cor. 3.2 | Same broad PLM family, improved estimator | High probability plus lower-order term | Two learners/reference classes | Four total-error components induced by class performance | Upper theorem | **Yes, for an upper only** | Supplies `O(n^{-1/2}+rho^2)` on the frozen face; cannot supply a lower. |
| Jin--Syrgkanis 2026, Thm. 6.1 | General linear functional | Quantile minimax | Fixed/anchored nuisance centers | `L2` neighborhoods around centers | Local/anchored distribution class | **No** | Need a theorem converting an anchored local experiment into public finite `H_n` classes while preserving learner access and the four-budget outer supremum. |
| Jin--Syrgkanis 2026, Thm. 7.5 | ECC numerator under a PLM restriction | Quantile minimax | Anchored `g,q` | Total `L2` radii | Local/anchored distribution class | **No** | Target is the ECC numerator. Turning it into the coefficient additionally uses constant variance, yet the public-class and loss/quantifier bridge still remains. |
| Jin--Mackey--Syrgkanis 2025, Thm. 3.1 | Binary-treatment PLM coefficient | Quantile error | Fixed nuisance estimates `h=(g,q)` | Anchored `L2` errors | Supremum over distributions compatible with the fixed anchor | **No** | Closest mechanism. It neither constructs one public class pair satisfying `H_n(rho,0)` and `H_n(0,rho)` nor accounts for an estimator that can refit those classes from the data. |
| Balakrishnan--Kennedy--Wasserman 2025, Thms. 1--2 | Quadratic/ECC functionals | Squared risk | Fixed pilots | Pilot `L2` radii | Anchored structure-agnostic class | **No** | Different target and loss in addition to the public-class bridge. It is a fuzzy-method ancestor, not a coefficient theorem. |
| Gu 2025 COLT note | PLM coefficient | Squared-error bracket | Black-box learners | Historical total errors | Open-problem formulation | **No** | Motivation only; no frozen mixed-face matching lower. |

## Lineage graph in words

The proof mechanism descends from the structure-agnostic fuzzy-hypothesis
lineage (P1-S5), through PLM-preserving product-radius constructions
(P1-S3/P1-S4). The statistical interface descends from the later public-class,
four-budget Appendix A.1 formulation (P1-S1). P1's contribution is the
nontrivial junction: the same finite Walsh family simultaneously realizes the
asymmetric public-class budgets and the fuzzy-mixture indistinguishability.
The latent-sign algebra itself is not claimed as a new proof method.

## Direct/routine collision decision

No inspected theorem has all of the following in one statement: same PLM
coefficient, expected absolute loss, `2n` tuples, public fit-able classes,
separate `H_n(rho,0)` and `H_n(0,rho)` budgets, the source outer/class-tailored
quantifiers, and an `Omega(rho^2)` lower on the frozen asymmetric face.

The gap is not removable by parameter substitution. It requires construction
and proof of public-class membership, including the full Walsh difference
class and localized complexity uniformly for `r>=rho`, while retaining the
same indistinguishable PLM mixtures. That is a material theorem-interface
bridge, though it uses a familiar fuzzy mechanism.

