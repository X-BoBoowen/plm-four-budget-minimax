# PLM-4B-FORM-A0 Collision Matrix

## Field-level comparison

| Result | Target/model | Learner input/access | Loss | Error coordinates | Conclusion | FU collision? | FL collision? |
|---|---|---|---|---|---|---|---|
| Gu et al. 2026, Thm. A.1 | bounded PLM coefficient, constant conditional residual variance | two class-tailored black-box classes, `2n` tuples, budgets known | expected absolute | four separate approximation/stochastic budgets | source bracket `L_A1 <= m <= U_A1` | lower side only | starting lower only |
| Gu 2026 TAME, Cor. 2.2/Prop. 2.3 | PLM, one shared class | one class and one stochastic radius | high-prob upper / expected absolute lower | `a,b,r` | matching `q+ab+r^2` | direct collision only on shared-class subexperiment | shared-class lower cannot realize `s=0,t=r` |
| Gu 2026 TAME, Cor. 3.2 | PLM, two learners | arbitrary initial fits plus branch-specific reference class | high-prob, `o(q)` remainder | four budgets through total errors | improves to `min{a(b+t)+(a+s)^2,b(a+s)+(b+t)^2}` | architecture near-collision, target mixed terms remain | supplies current upper to match, not lower |
| Jin--Syrgkanis 2026, Thms. 6.1/6.2 | general linear functionals | fixed/anchored nuisance estimates with `L2` radii | quantile/absolute variants | two total nuisance radii | product-radius lower, sometimes squared gamma term | no estimator | interface map to `H_n` is nontrivial, so not direct |
| Jin--Syrgkanis 2026, Thm. 7.5 | PLM restriction but target is ECC numerator | anchored `g,q` | quantile minimax | two total radii | `epsilon_g epsilon_q+q` | different target | cannot be inserted into coefficient/four-budget experiment |
| Jin--Mackey--Syrgkanis 2025, Thm. 3.1 | binary-treatment PLM coefficient | anchored nuisance estimates | quantile error | two total `L2` radii | first-order product lower | different noise/access | tempting but non-corollary for stochastic class radius |
| Jin--Mackey--Syrgkanis 2025, Thm. 3.2 | Gaussian treatment-noise PLM coefficient | exact noise law plus anchored estimates | quantile error | two total radii | product lower up to logs | adds Gaussian/unbounded-noise structure | same interface defect and forbidden model restriction |
| BKW 2025 v2, Thms. 1/2 | quadratic/ECC functionals around pilots | fixed pilot estimates | squared MSE | pilot `L2^2` radii | first-order minimax | different target/loss | not a PLM four-budget hard family |
| Liu--Mukherjee--Robins 2026 | quadratic/ECC SA models | fixed pilots, bases for HOIF | squared MSE/asymptotic admissibility | pilot radii | DML can be inadmissible for monotone-bias functionals | no native PLM estimator | no coefficient lower |
| Bonvini et al. 2024 | ATE hybrid model | nuisance pilots plus smoothness | MSE/inference | total errors + smoothness | faster hybrid estimator/lower | forbidden extra smoothness | different target/class |
| van der Laan et al. 2025 | linear causal functionals | fitted nuisances satisfying calibration/projection conditions | asymptotic normality | total fit rates | calibrated DML inference | conditions not implied by `H_n` | no minimax lower |

## Central-object collision decisions

### FU

No paper states the aspirational `q+(a+s^2)(b+t^2)+min(s,t)^2` upper under Appendix A.1. TAME is not a direct collision because its two-learner rate remains larger in G12--G14. It does, however, publish the nearest estimator architecture, making any weak “edit the score” proposal collide. Only a genuinely new cross-type cancellation theorem would differ.

### FL

No inspected theorem constructs an Appendix A.1 hard class pair with `(a,s;b,t)=(rho,0;0,rho)` and lower `q+rho^2`. Anchored-radius theorems have the right algebra but change access/quantifiers; treating them as direct corollaries would be invalid. No novelty credit follows from this non-collision.

## Standard-reduction audit

- High-probability TAME bounds can be clipped/integrated, but that standard step does not improve their rate.
- Anchored `L2` nuisance-radius lower bounds do not automatically become `H_n` class-complexity lower bounds because the learner's public class and data-dependent fitting access must be simulated.
- Lower bounds from distinct hard classes cannot be multiplied or added to create the missing mixed term.

## Collision verdict

`NO DIRECT FULL-FOUR-BUDGET COLLISION FOUND; NO NOVELTY CLAIM.` The strongest forward source substantially narrows the gap and raises the minimum originality bar, but it does not by itself trigger Terminal B.
