# B1-OP01 Resolution Audit

## Verdict

`PARTIALLY RESOLVED — SOURCE-EXACT RESIDUAL GAP EXISTS`

This verdict is based on the official and recent full-text theorem interfaces,
not on author language or a search non-hit.

## Source-exact question

For every horizon `T`, dimension `d`, finite action count `K`, bounded linear
contextual-bandit instance with arbitrarily/adversarially chosen action sets
`A_t`, and `(epsilon,delta)`-JDP learner whose private record at round `t` is
the context/reward pair and whose public output to other users is `a_{-t}`,
determine the minimax expected regret up to constants/polylogarithms. In
particular, decide whether the privacy price can be additive and independent
of `sqrt(T)`, as suggested by the lower term `d/(epsilon+delta)`, or whether an
adversarial context sequence forces a larger privacy term.

## 18-field comparison

| Field | Official interface (Azize--Basu 2024) | Newest proved interfaces | Exact residual |
|---|---|---|---|
| 1. learner/algorithm | Interactive JDP contextual-bandit policy | Chen et al. Algorithm 6; Sarmasarkar Algorithm 2; FLIPHAT | A source-exact adversarial-context JDP learner or a matching impossibility theorem |
| 2. observations/feedback | Current action set/context, selected action reward only | Same bandit feedback in the respective submodels | Same as official |
| 3. privacy model | `(epsilon,delta)`-JDP for all outputs except current user's action; context and reward private | Chen Def. 7 and Sarmasarkar Def. C.4 match; FLIPHAT Def. 2.1 also protects context/reward | No privacy-definition relaxation is needed or allowed |
| 4. adversarial/stochastic quantifiers | Context sets may be adversarial | Chen: i.i.d. contexts; FLIPHAT: i.i.d. arm contexts; Sarmasarkar M2: adversarial | Close the rate gap in adversarial M2/official quantifier |
| 5. instance class | Bounded dense linear rewards | Chen: bounded linear/GLM; Sarmasarkar: GLM incl. linear; FLIPHAT: sparse linear | Dense linear official class |
| 6. dimension/action/support | General `d`, finite `K`; no sparsity | Chen uses per-context span dimension `d_A`; Sarmasarkar finite `K`; FLIPHAT sparse `s*<<d` plus distribution conditions | General `d,K`; dimension and action dependence must be exposed |
| 7. target solution | Low-regret actions against per-context best action | Same | Same |
| 8. metric | Expected cumulative pseudo-regret | Chen expected regret; Sarmasarkar high-probability regret; FLIPHAT expected regret | Expected minimax regret; a high-probability result can transfer only with an explicit failure choice and bounded-regret conversion |
| 9. accuracy/confidence | Horizon regret under privacy `(epsilon,delta)` | Chen includes privacy failure `beta`; Sarmasarkar regret failure `zeta` and privacy `delta` | Uniformly valid parameter accounting on the official privacy range |
| 10. upper dependence | 2024: roughly `d sqrt(T) log T + d^(3/4) sqrt(T log(1/delta))/sqrt(epsilon)` | Chen stochastic: `sqrt(dT)+d^(3/2)/epsilon` for constant action span; Sarmasarkar adversarial: leading nonprivate term plus a privacy correction containing `sqrt(T/epsilon)` (up to dimensions/logs) | Remove or prove necessary the adversarial `T`-dependent privacy correction; not merely a polylog cleanup |
| 11. lower dependence | `Omega(sqrt(dT log K)+d/(epsilon+delta))` | He et al. establishes it already for stochastic contexts, hence also adversarial | Match it, or strengthen it in the same model enough to match the best adversarial upper bound |
| 12. computation | Efficient learner is scientifically relevant; source discusses polynomial algorithms | Chen amortized `poly(d,K)`; Sarmasarkar polynomial LP/convex optimization with stated per-round cost; FLIPHAT iterative sparse regression | A resolving upper theorem should remain polynomial in `T,d,K`; the lower fork has no computation issue |
| 13. observable/oracle quantities | Contexts/features and observed rewards; privacy parameters known | Chen uses a context distribution through i.i.d. sampling but not a known density; Sarmasarkar uses observed action sets; FLIPHAT assumes distributional regularity | No known context distribution, covariance oracle, or future context access |
| 14. uniqueness/nondegeneracy | No gap, margin, covariance, or unique-best-action assumption in minimax question | Chen Thm. 6.2 has no gap assumption; Thm. 6.3 adds one; FLIPHAT adds anti-concentration/margin; Sarmasarkar uses bounded GLM curvature | Gap-free dense linear setting |
| 15. requested result | Matching upper/lower; is JDP free; if not, minimal context conditions | All three questions only partially addressed | Resolve the adversarial-context branch without substituting stochastic contexts |
| 16. newest proved result | N/A | Chen resolves the stochastic-context `T` exponent; Sarmasarkar reaches adversarial contexts but not the privacy lower term; FLIPHAT resolves a sparse stochastic regime | The two advances do not compose: stochastic information weighting plus adversarial contexts is the missing bridge |
| 17. residual gap | N/A | Adversarial upper privacy term still scales with `sqrt(T)` while known lower privacy term is additive in `T` | A source-exact `T`-exponent gap, with dimension/privacy factors to be tracked |
| 18. scientific importance | Explicit official open question motivated by private recommendations | Recent results show the context quantifier, not the JDP definition, is now the decisive boundary | High: determines whether joint privacy is essentially free under worst-case user/context arrival |

## Why the 2025 `sqrt(T)+1/epsilon` statement does not close the source

Chen et al. v2 p. 4 draws `x_t` i.i.d. from `P`. Its Def. 7 (p. 20)
indeed uses the same context-and-reward adjacency as the source, and Thm. 6.2
(p. 23) is efficient. The mismatch is therefore not privacy bookkeeping; it is
the official adversarial-context quantifier. The theorem cannot be imported
after the fact because its information-weighted regression analysis uses the
stationary context distribution.

## Why the 2026 adversarial theorem remains partial

Sarmasarkar's M2 (p. 4) is genuinely adversarial and its JDP definition is
source-compatible. However, Thm. 6.2/J.8 retains a `sqrt(T/epsilon)`-type
privacy correction (with additional dimension, curvature and logarithmic
factors). The paper explicitly contrasts this with the `d/epsilon` lower term
and records a remaining privacy-correction gap. Generalizing rewards from
linear to GLM does not make this dependence matching on the linear subclass.

## Collision conclusion

No inspected theorem gives a source-exact adversarial-context upper bound with
additive `T`-independent privacy price, or a matching adversarial lower bound
that forces the current `sqrt(T)` privacy correction. The non-hit itself gets
no credit; the residual is certified by the positive mismatch between the
official lower theorem, Chen's stochastic quantifier, and Sarmasarkar's
adversarial upper dependence.

## Resolution boundary

Closed subregions: stochastic contexts with the current bounded linear model
(up to displayed dimension/log factors), sparse stochastic high-dimensional
contexts under FLIPHAT assumptions, and adversarial GLM upper-bound
feasibility. Not closed: matching minimax complexity under adversarial context
sets. This audit proposes no theorem and authorizes no proof or probe.
