# G07 Candidate-Theorem Consistency Checks

**Scope:** all seven generated cards, including the two killed during generation.  
**Codes:** `PASS` = no contradiction found; `CONDITIONAL` = coherent only with the stated qualification; `FAIL` = generation-killing defect. These checks do not validate any theorem.

## G07-I01 — One-Sided Optimality Certificates

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS`: a better bound is restricted to a globally optimal comparator; the anchor lower comparator is nonoptimal. |
| 2 | Online low-IBE lower bound | `PASS`: online lower bounds concern regret accumulation/exploration and do not rule out this offline optimal-comparator statement. |
| 3 | Squared-error convention | `PASS`: theorem uses the anchor's unsquared uniform `epsilon_BE`; no square reparameterization. |
| 4 | `epsilon_BE=0` | `PASS`: approximation term vanishes and only sampling/optimization terms remain. |
| 5 | `n->infinity` | `PASS`: target becomes linear `epsilon_BE`, the intended unresolved term. |
| 6 | Full coverage / approximate value iteration | `PASS`: linear unsquared residual dependence under stronger planning/coverage assumptions is compatible. |
| 7 | `H=1`, `d=1` | `PASS`: no positive-IBE lower claim is made; the upper reduces to a one-step linear decision bound. |
| 8 | Extreme coverage | `PASS`: finite `C` is required; the bound degrades with `C` and makes no finite claim for `C=infinity`. |
| 9 | Nonunique optimum | `PASS`: existence of one covered optimum suffices; the learner is not told which one. |
| 10 | Unobservable quantities | `CONDITIONAL`: the theorem's algorithm must discover a certificate from `D`; any implementation using `pi*`, its occupancy or the true Bellman operator triggers the kill floor. |
| 11 | Lower-candidate optimality/coverage | Not applicable. |
| 12 | Circular characterization | Not applicable; the certificate modulus is a proof object, not the theorem's assumed error parameter. |
| 13 | Statistical vs approximation terms | `PASS`: `epsilon_BE` and `sqrt(d/n)` are separate; logs and final tolerance are explicit. |
| 14 | Known corollary under stronger assumptions | `PASS WITH RISK`: exact-setting linearity is not obtained from the checked stronger-closure/full-coverage theorems without violating the baseline. |

**Corrections made during generation:** required an explicit polynomial-time finite-input target and prohibited a hidden occupancy/separation oracle.  
**Gate:** `PASS TO TOURNAMENT INPUT`.

## G07-I02 — Mean-Cancelled Optimal Hard Family

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS`: the rate matches, rather than exceeds, the anchor upper; it strengthens the lower by making the comparator optimal. |
| 2 | Online low-IBE lower bound | `PASS`: another lower bound is compatible and uses a different information model. |
| 3 | Squared-error convention | `PASS`: the hard family is required to have unsquared uniform IBE at most `epsilon_BE`. |
| 4 | `epsilon_BE=0` | `PASS`: only the `n^{-1/2}` term survives; the construction cannot claim persistent approximation hardness at exact completeness. |
| 5 | `n->infinity` | `PASS CONDITIONALLY`: hidden directions must be outside the tuple support, so infinite repetitions do not reveal the sign; this is a core construction obligation. |
| 6 | Full coverage / approximate value iteration | `PASS`: the family has only mean coverage; strengthening to conditional/full coverage may destroy the lower bound. |
| 7 | `H=1`, `d=1` | `PASS`: theorem fixes `H` up to 3 and `d` up to 6; the sequential cancellation mechanism is not claimed at `H=1` or necessarily `d=1`. |
| 8 | Extreme coverage | `PASS`: `C<=C0` is constant and must not hide `epsilon_BE` dependence. |
| 9 | Nonunique optimum | `PASS`: theorem needs at least one globally optimal covered policy; uniqueness is not required unless used to hide signs. |
| 10 | Unobservable quantities | `PASS`: no learner receives hidden signs, transitions or optimal information. |
| 11 | Optimality and coverage of lower comparator | `CONDITIONAL`: both are explicit theorem obligations; the symbolic feasibility test must reject the family if either fails. |
| 12 | Circular characterization | Not applicable. |
| 13 | Statistical vs approximation terms | `PASS`: the two sources appear additively in the minimax lower target and have different constructions/scales. |
| 14 | Known corollary under stronger assumptions | `PASS`: Appendix D cannot be cited directly because its covered comparator is nonoptimal; the mean-cancellation gadget is genuinely additional. |

**Corrections made during generation:** fixed constant `H,d,|A|`, constant `C`, expected-risk convention and information-theoretic scope.  
**Gate:** `PASS TO TOURNAMENT INPUT`.

## G07-I03 — Optimal-Action Margin Exponent

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS`: at `alpha=0` the proposed exponent is `1/2`; stronger margins define a subclass not covered by the anchor lower statement. |
| 2 | Online low-IBE lower bound | `PASS`: online regret lower bounds need not satisfy the offline optimal-policy margin condition. |
| 3 | Squared-error convention | `PASS`: exponent applies to unsquared `epsilon_BE`. |
| 4 | `epsilon_BE=0` | `PASS`: approximation term vanishes. |
| 5 | `n->infinity` | `PASS`: leaves the margin-dependent misspecification rate. |
| 6 | Full coverage / approximate value iteration | `PASS`: the proposed rate may be looser than a stronger-assumption AVI result but does not contradict it. |
| 7 | `H=1`, `d=1` | `PASS WITH QUALIFICATION`: the upper remains meaningful; matching positive-IBE lower families must use `H>=2` because terminal exact-linear rewards can force zero IBE at `H=1`. |
| 8 | Extreme coverage | `PASS`: `C` remains explicit; the margin condition does not replace coverage. |
| 9 | Nonunique optimum | `PASS AFTER FIX`: gap is to the best strictly suboptimal action outside the optimal action face, so harmless ties have gap zero. |
| 10 | Unobservable quantities | `PASS`: `K,alpha` may be unknown to an adaptive algorithm; the theorem can state instance-adaptive bounds without giving optimal actions. |
| 11 | Lower-candidate optimality/coverage | `CONDITIONAL`: a matching family must retain a covered global optimum for each fixed `alpha`. |
| 12 | Circular characterization | `PASS`: action-gap distribution is an environment/occupancy property defined before learning and is not the output regret. |
| 13 | Statistical vs approximation terms | `PASS`: `sqrt(d/n)` is separate; a sharper margin-dependent statistical term is optional, not silently conflated. |
| 14 | Known corollary under stronger assumptions | `CONDITIONAL`: gap/fast-rate prior work creates high collision risk. Survival requires a matching IBE-exponent curve under the exact feature-mean setting, not merely a positive-gap corollary. |

**Corrections made during generation:** replaced a raw unique-action gap by a tie-safe optimal-face gap and restricted the lower endpoint away from `H=1`.  
**Gate:** `PASS TO TOURNAMENT INPUT — COLLISION-SENSITIVE`.

## G07-I04 — Optimal-Occupancy Transversality Boundary

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS`: the worst case may have vanishing transversality and recover square-root sensitivity; the linear branch is conditional. |
| 2 | Online low-IBE lower bound | `PASS`: the transversality/data-subspace object is offline-specific. |
| 3 | Squared-error convention | `PASS`: target is linear in unsquared IBE when the local angle is positive. |
| 4 | `epsilon_BE=0` | `PASS`: approximation loss vanishes. |
| 5 | `n->infinity` | `PASS`: the angle controls the remaining approximation term. |
| 6 | Full coverage / approximate value iteration | `PASS`: local full rank implies positive angle, consistent with linear AVI sensitivity. |
| 7 | `H=1`, `d=1` | `PASS`: no data-null tangent exists when the one observed direction spans the feature line; otherwise `kappa=0` and no linear branch is asserted. |
| 8 | Extreme coverage | `PASS`: mean coverage `C` and local transversality `kappa` play separate roles; either can make the bound vacuous. |
| 9 | Nonunique optimum | `PASS AFTER FIX`: define the statistic on covered optimal faces and do not treat motion inside a value-flat face as harmful. |
| 10 | Unobservable quantities | `CONDITIONAL`: `kappa` is a characterization parameter, not learner input. The information-theoretic learner must still be defined from tuples; a polynomial-time claim requires a separately stated representational oracle and cannot count as exact-baseline computation. |
| 11 | Lower-candidate optimality/coverage | `CONDITIONAL`: the tangency subclass must exhibit a covered global optimum, not merely an arbitrary boundary point. |
| 12 | Circular characterization | `PASS WITH RISK`: tangent contact is defined from the feasible feature-occupancy body and data span, not learned regret. It fails if later algebra shows equivalence to standard covariance coverage. |
| 13 | Statistical vs approximation terms | `PASS`: both are scaled by conditioning `1/kappa` but remain separate. |
| 14 | Known corollary under stronger assumptions | `CONDITIONAL`: a one-way local-coverage upper would be too close to standard coverage results; matching order-of-contact lower behavior is mandatory. |

**Corrections made during generation:** replaced “conditional covariance coverage” by an optimal-face tangent/order-of-contact object, avoiding a mere coverage strengthening; separated information-theoretic characterization from optional computation.  
**Gate:** `PASS TO TOURNAMENT INPUT — MUST PROVE NON-EQUIVALENCE TO STANDARD COVERAGE`.

## G07-I05 — Optimal-Policy Disagreement Modulus

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS` in isolation. |
| 2 | Online low-IBE lower bound | `PASS` in isolation. |
| 3 | Squared-error convention | `PASS` in isolation. |
| 4 | `epsilon_BE=0` | `CONDITIONAL`: raw disagreement may remain positive among tied optima even when regret is zero. |
| 5 | `n->infinity` | `CONDITIONAL`: indistinguishable off-support models may persist, but their decision relevance needs value weighting. |
| 6 | Full coverage / approximate value iteration | `PASS` only if version-space disagreement collapses. |
| 7 | `H=1`, `d=1` | `FAIL AS CHARACTERIZATION`: unweighted action disagreement can be large with arbitrarily small or zero value loss. |
| 8 | Extreme coverage | `PASS` only qualitatively. |
| 9 | Nonunique optimum | `FAIL WITHOUT VALUE WEIGHTS`: disjoint tie-breaking rules create artificial disagreement. |
| 10 | Unobservable quantities | `CONDITIONAL`: version-space optimization is information-theoretic and not a baseline oracle. |
| 11 | Lower-candidate optimality/coverage | Would have been an explicit obligation. |
| 12 | Circular characterization | `FAIL DILEMMA`: unweighted disagreement does not control regret; gap/value weighting makes it close to the decision loss and to Ordec. |
| 13 | Statistical vs approximation terms | Not completed in a noncircular formula. |
| 14 | Known corollary under stronger assumptions | `FAIL`: Liu--Snyder--Wei's 2026 Ordec already formalizes the robust policy-versus-model game over a confidence set at greater generality. |

**Generation disposition:** `FAILED AT GENERATION`. The defect is not repaired by changing notation; the useful object collides with Ordec and the non-value-weighted object fails boundary checks.

## G07-I06 — Approximate-Optimality Exponent Interpolation

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS`: for constant `Delta`, the target is square-root order; at `Delta=0`, the anchor lower does not apply because its comparator is nonoptimal. |
| 2 | Online low-IBE lower bound | `PASS`: different data and regret model. |
| 3 | Squared-error convention | `PASS`: `sqrt(epsilon_BE(epsilon_BE+Delta))` uses the unsquared anchor parameter. |
| 4 | `epsilon_BE=0` | `PASS`: approximation term is zero for every `Delta`, consistent with exact Bellman completeness and the anchor comparator guarantee. |
| 5 | `n->infinity` | `PASS`: the two-parameter approximation term remains. |
| 6 | Full coverage / approximate value iteration | `PASS`: stronger coverage may yield a sharper linear bound; the proposed upper is not contradictory. |
| 7 | `H=1`, `d=1` | `PASS WITH QUALIFICATION`: no positive-IBE exponent lower is claimed specifically in the terminal one-dimensional bandit case. |
| 8 | Extreme coverage | `PASS`: dependence on comparator coverage remains explicit. |
| 9 | Nonunique optimum | `PASS`: `Delta` is value-based and comparison is to any declared covered comparator; exact endpoint permits any covered optimum. |
| 10 | Unobservable quantities | `PASS CONDITIONALLY`: the learner need not know `pi_Delta`; an adaptive theorem should not require knowing `Delta`, although the bound may be stated in terms of it. |
| 11 | Lower-candidate optimality/coverage | `PASS AS OBLIGATION`: each hard instance must provide a `Delta`-optimal covered comparator under the same definition. |
| 12 | Circular characterization | `PASS`: `Delta` is comparator suboptimality in the true MDP, defined independently of the learned policy's regret. |
| 13 | Statistical vs approximation terms | `PASS AFTER FIX`: statistical error stays additive as `sqrt(d/n)`; it is not inserted into the geometric mean, which would incorrectly degrade to `n^{-1/4}` for constant `Delta`. |
| 14 | Known corollary under stronger assumptions | `PASS WITH HIGH RISK`: direct performance-difference/add-`Delta` results are explicitly below the kill floor; no checked source gives the nonadditive IBE exponent transition. |

**Corrections made during generation:** kept statistical error outside the interpolation law and made comparison relative to `pi_Delta`, avoiding the trivial `+Delta` conversion to optimal regret.  
**Gate:** `PASS TO TOURNAMENT INPUT`.

## G07-I07 — Information-versus-Polynomial-Time Optimality

| # | Required check | Outcome |
|---|---|---|
| 1 | Anchor Theorems 3.1/4.1 | `PASS` at a purely logical level: the anchor polynomial algorithm achieves square root, not linear. |
| 2 | Online low-IBE lower bound | `CONDITIONAL`: known interactive hardness/lower results use a different learner-information model. |
| 3 | Squared-error convention | `PASS` in the desired statement. |
| 4 | `epsilon_BE=0` | `FAIL FOR GENERIC HARDNESS TRANSFER`: the anchor is polynomial-time at zero IBE, so existing exact-realizability hardness cannot be imported unchanged. |
| 5 | `n->infinity` | The desired runtime gap would have to persist, but no offline reduction establishes it. |
| 6 | Full coverage / approximate value iteration | Any reduction using explicit/generative access changes the model and is irrelevant. |
| 7 | `H=1`, `d=1` | `PASS` only by excluding trivial regimes through the reduction's dimension scaling. |
| 8 | Extreme coverage | Desired family requires constant `C`; known hardness constructions do not verify this anchor coefficient. |
| 9 | Nonunique optimum | Could be handled, but no construction exists. |
| 10 | Unobservable quantities | `FAIL IN CLOSEST REDUCTION`: Kane et al. give interactive/query access rather than the frozen tuple input. |
| 11 | Lower-candidate optimality/coverage | `FAIL AS CURRENT PROGRAM`: no baseline-preserving reduction verifies low uniform IBE and covered global optimality. |
| 12 | Circular characterization | Not applicable. |
| 13 | Statistical vs approximation terms | Desired theorem distinguishes runtime from sample complexity, but existing evidence does not. |
| 14 | Known corollary under stronger assumptions | `FAIL`: the only credible hardness bases depend on changed access/realizability assumptions and cannot justify the proposed separation. |

**Generation disposition:** `FAILED AT GENERATION`. The complexity model is explicit, but there is no credible reduction, oracle barrier or cryptographic foundation that preserves the frozen assumptions.

## Cross-card consistency conclusion

- No surviving exact-setting candidate adds policy completeness, all-action coverage, generative access, known optimal information, exact `Q*` realizability or a stronger transition model.
- G07-I01 and G07-I02 remain mutually exclusive answer branches but are distinct research programs: certificate construction versus a mean-cancelled indistinguishability family.
- G07-I03 uses decision-margin mass; G07-I04 uses optimal-occupancy tangent geometry; G07-I05 used version-space information geometry and was killed. They are not three restatements of one parameter.
- G07-I06 survived only after excluding both `existing bound + Delta` and direct performance-difference corollaries.
- G07-I05 and G07-I07 are recorded as `FAILED AT GENERATION`; no replacement was introduced.
