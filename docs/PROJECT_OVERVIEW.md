# Project overview

## The problem

The project asks how four public nuisance budgets combine in a bounded partially linear model (PLM). The outcome class has an approximation budget `a` and stochastic budget `s`; the propensity class has an approximation budget `b` and stochastic budget `t`. The target is a statistical coefficient in the conditional-mean PLM, measured by expected absolute error. The exact information order is stated in the [Master-R13 source](../paper/master_r13/main.tex) and summarized by its [claim ledger](../paper/master_r13/MANUSCRIPT_CLAIM_LEDGER.md).

The central question is not whether product error matters. It is whether a product-only summary misses direction-specific interactions when approximation and stochastic resolution are kept separate.

## Argument chain

1. Define the public, represented class-pair experiment and its four known pre-data budget certificates.
2. Set `q=n^(-1/2)`, `A=a+s^2`, `B=b+t^2`, `M=(s\wedge t)^2`, `O=t(a\wedge t)`, and `P=s(b\wedge s)`.
3. Use the inherited TAME two-branch upper architecture to obtain a pair-specific Borel upper rule, then close the sequential-M1, all-budget, boundary, and outer-supremum interfaces in the stated theorem field.
4. Retain the inherited `q+AB+M` lower structure.
5. Prove separate lower witnesses for the directional `O/P` terms. On explicit legal rays, these terms change the nuisance order from `r^3` to `r^2` when `q` is suppressed for comparison.
6. Combine the five component lower bounds by maximum-to-sum algebra. A stronger secondary construction places them in one engineered public pair at each fixed sample-size/budget cell.
7. Treat the empty and shared-envelope saturation boundaries separately.

The [scientific result map](SCIENTIFIC_RESULT.md) gives the formal statement. The [proof index](THEOREM_AND_PROOF_INDEX.md) maps each step to public evidence.

## Genuine advance and inherited structure

The primary new contribution is matching necessity of the directional `O/P` terms. The public positioning audit records the same hierarchy: [O/P primary, TAME and `q+AB+M` inherited, same-pair coexistence secondary](../audit/plm_4b_c7_final_bounded_revision_r0/POSITIONING_AUDIT.md).

The project does not claim the TAME editing/calibration architecture as new. It also does not claim the Gu–Yin–Cai–Fan `q+AB+M` lower structure, the structure-agnostic/fixed-pilot framework, or fuzzy/product-testing ancestry as new. Master-R13 gives the equation-level comparison in its [prior-work and limitations section](../paper/master_r13/main.tex).

The Level-2 same-public-pair result is real but secondary. It is an engineered, sample-size- and budget-cell-dependent Walsh construction. The scalar global Q1 lower already follows from component-specific legal pairs under the outer supremum. The same-pair result answers a fixed-cell coexistence objection; it is not a prerequisite for global assembly.

## Theorem field

The four-budget characterization is limited to:

- one fixed nonempty infinite standard-Borel ambient covariate space;
- bounded variables, target, nuisances, residuals, and public candidates;
- conditionally constant treatment-residual variance;
- four known, declared, pre-data upper-budget certificates;
- sequential-M1 represented class access;
- pair-specific arbitrary Borel rules;
- `2n` observations and expected-`L1` target error;
- constants pointwise in fixed `rho`.

These restrictions are part of the result, not implementation details. They are documented in [Theorem 1 and the access table](../paper/master_r13/main.tex), [ASSUMPTION_LEDGER.md](../paper/master_r13/ASSUMPTION_LEDGER.md), and the [claim-boundary rules](../strategy/plm_4b_c7_final_bounded_revision_r0/CLAIM_BOUNDARY_RULES.md).

## Boundary and nonclaims

The theorem records three variance-envelope strata: an empty experiment above the envelope, a matching characterization under lower-endpoint slack, and a saturation stratum with a parametric bound. Constants in the slack stratum are not uniform as the saturation boundary is approached.

The archive makes no finite-space matching, heteroskedastic, unknown-budget, adaptive, common-rule, efficient, computational, confidence-interval, causal, potential-outcomes, practical-superiority, or general-functional claim. It also makes no priority, firstness, or collision-free claim.

Master-R13/Candidate-C11 are the controlling pair; Master-R12/Candidate-C10 are their immediate parent, while Master-R11/Candidate-C9 and Master-R10/Candidate-C8 remain earlier historical lineage. Formal progress remains exactly 92%; a proposed 95% status has not been adopted. Author review and responsibility are recorded, while independent external-human peer review or audit is not established. All substantive main text ends on page 9, with non-counted material beginning on page 10. The archive does not establish acceptance. These archive facts are not evidence of submission, novelty, priority, an OpenReview action, or an arXiv posting.

## Why the archive preserves negative work

The final result emerged from a research process that recorded failed, killed, parked, corrected, and superseded routes. [Lessons from G07](../LESSONS_FROM_G07.md) explains why an initially promising program did not merit formalization; [IDEA_RANKING.md](../ideas/IDEA_RANKING.md) and [KILLED_IDEAS.md](../ideas/KILLED_IDEAS.md) preserve the dispositions. The archive keeps those records because they document scope discipline and prevent a successful final theorem from erasing failed routes.

Read [RESEARCH_TIMELINE.md](RESEARCH_TIMELINE.md) for the chronology and [DECISION_AND_PHASE_MAP.md](DECISION_AND_PHASE_MAP.md) for the governance semantics.
