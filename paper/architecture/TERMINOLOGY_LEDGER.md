# Frozen Terminology Ledger

Freeze time: `2026-08-14T18:09:33.1705157+08:00`.

Status: `CANONICAL FOR ALL FUTURE PLM-4B ARCHITECTURE AND DRAFTING`.

| Canonical term | Fixed meaning / first-use definition | Prohibited drift |
|---|---|---|
| partially linear model (PLM) | the frozen bounded partially linear observation model and scalar coefficient target | generic semiparametric model; causal model without qualification |
| black-box nuisance learner | a learner represented by its public class/interface and declared budgets, without truth access | foundation model; oracle learner; adaptive learner |
| approximation budget | `a` for outcome and `b` for propensity: public upper bounds on population L2 class approximation | bias estimate; realized approximation error |
| stochastic budget | `s` for outcome and `t` for propensity: public localized/all-radii stochastic-complexity bounds | sample error; observed variance; generic capacity |
| opposing stochastic capacity | the stochastic budget of the other nuisance: `t` opposing `a`, and `s` opposing `b` | opposite noise; cross capacity without definition |
| capacity-truncated cross-interaction | `t(a wedge t)` or `s(b wedge s)`, switching from a product to a square at the opposing capacity | clipped error; capped product; regularization artifact |
| M1 measurable/separable convention | fixed countable pointwise-dense measurable class representation with Borel approximate selection | arbitrary-class equivalence; new statistical assumption |
| O orientation | outcome approximation `a` interacting with propensity stochastic capacity `t`, yielding `O=t(a wedge t)` | outcome branch; TAME O estimator when discussing the lower mechanism |
| P orientation | propensity approximation `b` interacting with outcome stochastic capacity `s`, yielding `P=s(b wedge s)` | mirror O; symmetric corollary |
| matching minimax characterization | two-sided universal-constant expected-L1 law `m_M1 asymp q+AB+M+O+P` | exact constant; asymptotic equality; optimal algorithm claim |
| public/budget-aware selector | the O/R routing rule using declared public budgets | adaptive selector; data-driven budget estimator; practical tuner |
| product-rate intuition | the conventional account based on products of nuisance-error radii | product theorem; universal DML law |
| positive thickening | unchanged O/P hard families under small positive unused declared budgets | perturbation robustness in all directions |

Notation is fixed as `q=n^-1/2`, `A=a+s^2`, `B=b+t^2`,
`M=(s wedge t)^2`, `O=t(a wedge t)`, `P=s(b wedge s)`, and
`X=AB+M+O+P`.
