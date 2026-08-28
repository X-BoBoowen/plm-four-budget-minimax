# B1-OP03 Resolution Audit

## Verdict

`STILL OPEN — CURRENT RESULTS DO NOT REACH THE OFFICIAL TARGET`

The source remains scientifically important, but the full residual fails the
frozen one-central-bridge allocation gate.

## Source-exact question

For every unknown payoff matrix `A in R^{n x m}`, with adaptive access to a
queried entry through independent zero-mean 1-subgaussian noise, output with
probability at least `1-delta` a standard `epsilon`-approximate Nash
equilibrium. Characterize the optimal instance-dependent sample complexity as
`Theta(H1(A,epsilon) log(1/delta)+H2(A,epsilon))`, including nonunique and
mixed equilibria.

## 18-field comparison

| Field | Official interface (Maiti 2025) | Jiang--Zhang 2026 / ancestors | Exact residual |
|---|---|---|---|
| 1. learner/algorithm | Adaptive fixed-confidence pure-exploration learner | LP support identification plus stochastic resolving; ancestor algorithms for n-by-2 and strict PSNE | Optimal adaptive learner paired with a matching lower characterization |
| 2. observations | Query `(i,j)`, observe `A_ij+eta_t` | Same entry-query flavor | Same |
| 3. sampling model | Zero-mean 1-subgaussian noise | Jiang--Zhang assumes bounded noisy observations/zero-mean noise; ancestors use subgaussian-type models | Exact subgaussian class and adaptivity must be stated |
| 4. adversarial/stochastic | Learner adaptively chooses entries; noise stochastic | Jiang--Zhang begins with largely uniform empirical matrices and staged allocation; ancestors specialized | General adaptive query model |
| 5. instance class | General rectangular matrix, equilibrium may be nonunique | Jiang--Zhang allows potentially nonunique games but selects a basic optimal solution; ancestors: n-by-2 unique NE or strict PSNE | General games without uniqueness/nondegeneracy |
| 6. dimension/action/support | General `n,m`, any equilibrium support | Jiang bounds depend on `m=m1*m2`, selected basis sizes `d*,d0`; ancestors restrict columns or `k=1` | Intrinsic dependence should adapt to support/geometry without assuming it |
| 7. solution notion | Standard exploitability-based epsilon-NE for both players | Def. 1 Euclidean-close NE; Def. 2 suboptimality-gap NE; final guarantee is for expectations of randomized outputs | High-probability standard epsilon-NE output, not merely NE of `E[output]` or Euclidean closeness |
| 8. metric | Total sample count | Total samples, but Jiang's primary theorem controls bias/expected output | Same fixed-confidence sample complexity |
| 9. accuracy/confidence | Accuracy epsilon with probability `1-delta` | Jiang reuses epsilon-like symbols for accuracy/failure and states guarantees on `E[bar x]`; support stages have high-probability events | Separate `(epsilon,delta)` quantifiers on the returned policy pair |
| 10. upper dependence | Generic `O(n log(n/delta)/epsilon^2)`; target instance-dependent improvement | Jiang Thm. 6/Cor. 1: combinations of `m,delta_gap,sigma0,sigma,d*,d0` and `1/epsilon` or `1/epsilon^2` | Convert to source solution/confidence and establish optimal dependence |
| 11. lower dependence | Desired `Omega(H1 log(1/delta)+H2)` | Matching lower only in n-by-2 or strict-PSNE ancestors; no general lower for Jiang constants | General same-model lower bound |
| 12. computation | Not the primary source target, but implementable sampling is relevant | LPs polynomial; parameter estimation invokes a mixed-integer optimization oracle for some quantities | A full characterization should distinguish sample from computational complexity |
| 13. observable/oracle quantities | `H1,H2` may depend on unknown `A`; algorithm should adapt | `delta,sigma,sigma0` are functions of `A`; some are estimated, with mixed-integer oracle support | Intrinsic quantities must be well-defined for all games and algorithmically adaptive; analysis parameters alone are insufficient |
| 14. uniqueness/nondegeneracy | None | Selected basis is nonsingular by construction; n-by-2 ancestor assumes unique NE; strict PSNE ancestor is strongly nondegenerate | Nonunique/degenerate games included |
| 15. requested result | Tight instance-dependent `H1,H2` characterization | General upper analysis plus special-case matching ancestors | Necessity, sufficiency, and confidence decomposition in one native model |
| 16. newest proved result | N/A | First broad LP-based instance-dependent upper guarantee with nonunique games | Important progress, not an optimal characterization |
| 17. residual gap | N/A | Solution notion, confidence quantifier, general lower bound, and intrinsic-characterization fields all remain unmatched | At least three independent obligations: characterize hardness, attain it, prove necessity |
| 18. scientific importance | Foundational multi-agent pure exploration | High if solved | High, but current bounded allocation cannot isolate one decisive bridge |

## Why `sigma`, `sigma0`, and `delta_gap` are not yet `H1,H2`

They are mathematically defined functions of `A`, not merely arbitrary tuning
knobs. Jiang--Zhang also gives finite-sample estimation procedures for some of
them. Nevertheless, the paper proves an upper analysis, not necessity. The
constants depend on a selected LP basis and worst candidate bases, and no
same-model lower theorem shows that these exact combinations govern all
algorithms. Calling them the optimal intrinsic characterization would reverse
the direction of the theorem.

## Interface failures of the newest upper theorem

The source asks for a returned strategy pair that is a standard epsilon-NE
with probability at least `1-delta`. Jiang--Zhang's central guarantee controls
the suboptimality gap or Euclidean distance of `E[bar x]` and `E[bar y]`.
Linearity does not automatically turn this into a high-probability guarantee
for the realized returned pair, and Euclidean closeness is only one-way
related to exploitability. These are substantive quantifier/solution-notion
differences, not notation.

## Collision and allocation conclusion

The n-by-2 and strict-PSNE papers provide valid matching evidence only for
their restricted instances. Ito et al. is an online regret theorem, not a
fixed-confidence pure-exploration characterization. No direct resolving
collision was identified, but that non-hit supplies no openness credit. The
positive official/newest interface mismatch establishes that the target has
not been reached. The residual is not selected because the full source needs
independent characterization, algorithmic, and lower-bound breakthroughs.
