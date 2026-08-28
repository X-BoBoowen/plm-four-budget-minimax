# Phase 1R5A Decisiveness and Kernel-Terminability Audit

## Audit scope

No record survives Stage 0 as `OBJECT-VALID`, so no record can enter candidate
specification.  To prevent a hard closure from hiding a potentially decisive
fork, the complete twelve-field audit is nevertheless recorded for all six
objects.  Terminability and research eligibility are kept distinct: a perfectly
decidable standard calculation is not a research kernel.

## R5-O01

| Field | Required content |
|---|---|
| Frozen question | Do exact ridge deletion effects and infinitesimal IF scores induce the same weak ordering? |
| Positive certificate | all pairwise score-difference signs agree exactly |
| Negative certificate | one pairwise sign/tie disagreement |
| Completeness argument | the two finite score vectors determine the entire weak order |
| Maximum symbolic/computational scope | one rational matrix inverse and `O(n^2)` sign checks |
| What counts as search failure | none; exact arithmetic returns one branch |
| Why search failure is or is not evidence | not applicable; solver failure would be non-evidence |
| Need for infinite-horizon lift | no |
| Need for all-class theorem | no |
| Post-kernel unresolved bridge | the whole ICLR novelty/significance bridge remains; the output is PRESS arithmetic |
| Inconclusive risk | `LOW` mathematically, fatal paper-floor risk |
| Terminability verdict | `T2 PASS`, then `CLOSE — STANDARD MATHEMATICS` |

## R5-O02

| Field | Required content |
|---|---|
| Frozen question | Are exact finite-trajectory attributions invariant under all declared adjacent sample swaps? |
| Positive certificate | every affine swap difference vanishes on the reachable vectors |
| Negative certificate | one nonzero exact validation projection |
| Completeness argument | adjacent transpositions generate all finite reorderings |
| Maximum symbolic/computational scope | finite rational matrix products at the declared horizon |
| What counts as search failure | none for the identity; all swaps are finite |
| Why search failure is or is not evidence | a missed swap is implementation failure, not mathematics |
| Need for infinite-horizon lift | no for the frozen question |
| Need for all-class theorem | no |
| Post-kernel unresolved bridge | none mathematically, but the exact object is R2-G03's affine order commutator |
| Inconclusive risk | `LOW` |
| Terminability verdict | `T2 PASS`, then `CLOSE — HISTORICAL REOPENING` |

## R5-O03

| Field | Required content |
|---|---|
| Frozen question | Is top-`p` support constant over each known-state probability interval polytope? |
| Positive certificate | all feasible order/cumulative cells yield one support |
| Negative certificate | two rational feasible points yield different supports |
| Completeness argument | finitely many token orderings partition the simplex; rational LP decides each cell |
| Maximum symbolic/computational scope | finite states times factorial alphabet order cells, reducible to LP feasibility |
| What counts as search failure | only an exhaustive certified infeasibility result after all cells; numerical non-hit is not evidence |
| Why search failure is or is not evidence | the proved order-cell partition makes certified exhaustion evidence under known-state access |
| Need for infinite-horizon lift | no for known states; yes if rephrased as black-box language extraction |
| Need for all-class theorem | no for known states; representation theorem required for hidden states |
| Post-kernel unresolved bridge | under known states the output is only robust sorting; under black-box access the bridge is fatal |
| Inconclusive risk | `LOW` in the trivialized known-state cell, `HIGH` in the ML extraction cell |
| Terminability verdict | `T1/T2 PASS` only after trivializing access; `CLOSE — STANDARD MATHEMATICS` |

## R5-O04

| Field | Required content |
|---|---|
| Frozen question | Do positive-example NSP labels make polynomial-state fixed-length ADFAs efficiently PAC-learnable? |
| Positive certificate | finite padded reduction from a conventional learner/instance |
| Negative certificate | Kearns--Valiant cryptographic hardness transferred by Corollary 3.4.1 |
| Completeness argument | existing Theorem 3.4 gives the exact implication and its contrapositive under assumptions |
| Maximum symbolic/computational scope | polynomial finite DFA transformation |
| What counts as search failure | not applicable; the theorem already decides the object |
| Why search failure is or is not evidence | no search is authorized or needed |
| Need for infinite-horizon lift | no |
| Need for all-class theorem | supplied by the existing class-level reduction |
| Post-kernel unresolved bridge | none; this is why it is a collision, not a candidate |
| Inconclusive risk | `LOW` |
| Terminability verdict | `T4 PASS`, then `CLOSE — DIRECT COLLISION` |

## R5-O05

| Field | Required content |
|---|---|
| Frozen question | What is the exact sign of the truncated/exact hypergradient inner product on one finite quadratic? |
| Positive certificate | exact positive algebraic sign |
| Negative certificate | exact zero/negative sign |
| Completeness argument | trichotomy of one real algebraic scalar is exhaustive |
| Maximum symbolic/computational scope | finite matrix powers through `T` steps and exact sign isolation |
| What counts as search failure | none; inability to isolate the sign is a solver/certificate failure |
| Why search failure is or is not evidence | only a certified sign is evidence |
| Need for infinite-horizon lift | no |
| Need for all-class theorem | no |
| Post-kernel unresolved bridge | any general characterization or algorithmic consequence would be a second, independent theorem beyond this scalar check |
| Inconclusive risk | `LOW` for the scalar, `HIGH` for a paper-level lift |
| Terminability verdict | `T2 PASS`, then `CLOSE — STANDARD MATHEMATICS` |

## R5-O06

| Field | Required content |
|---|---|
| Frozen question | Is the generalized upper composition differentiable at the LLUC degeneracy exactly under the recorded vanishing-order condition? |
| Positive certificate | verify the condition and Wu et al. assumptions |
| Negative certificate | one limiting path violating the ratio condition |
| Completeness argument | Wu et al. Lemma B.6 proves iff |
| Maximum symbolic/computational scope | finite polynomial leading-order comparison |
| What counts as search failure | not applicable; theorem specialization decides it |
| Why search failure is or is not evidence | no search is needed |
| Need for infinite-horizon lift | no |
| Need for all-class theorem | supplied by the existing local iff theorem |
| Post-kernel unresolved bridge | none; the proposed contribution already exists |
| Inconclusive risk | `LOW` |
| Terminability verdict | `T4 PASS`, then `CLOSE — DIRECT COLLISION` |

## R4-O01 negative-control comparison

None of the six forks repeats R4-O01 *as an executable kernel*: their finite
answers are genuine T1/T2/T4 certificates, not existential search versus an
all-class negative theorem.  That success is insufficient for eligibility.
Three are merely standard computations, two are already published, and one
reopens an old project object.  The terminability gate therefore prevents an
R4-style inconclusive execution, while the collision/history/significance gates
prevent trivial decidability from being mistaken for research value.

## Audit conclusion

There are zero `OBJECT-VALID` records and therefore zero legal candidate files.
No missing full text or unbounded fork remains that could justify an evidence-
gap repeat.
