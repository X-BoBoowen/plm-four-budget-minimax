> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-UPPER-R1 Review — Minimax-Quantifier Emphasis

## Assessment boundary

This review checks the exact
`sup_classes inf_estimator sup_distributions` direction and the claim that one
frozen estimator witnesses the upper bound for every public class pair.

## Overall assessment

The intended quantifier direction is correct: construct a class-dependent,
budget-aware estimator first, bound its worst distributional risk, then take
the outer class supremum. The proof fails before that chain can be invoked,
because the frozen estimator has constant loss on one legal class pair while
its claimed envelope vanishes.

## Strengths

- No `sup/inf` exchange is used.
- Public class and budget dependence is distinguished from forbidden
  dependence on the true distribution or realized nuisance errors.
- The negative result is carefully estimator-specific and does not claim a
  minimax lower bound.

## Reject-level concerns

1. Loose declared budgets are legal. The selector must remain safe when the
   actual class is easier than its budget. The counterexample exploits exactly
   this quantifier.
2. A small algebraic D score does not certify a nondegenerate D moment.
3. Since the exhibited class pair is finite and fully measurable, no appeal
   to technical conventions saves the estimator.
4. The source Theorem A.1 may still be true by a different constant-factor
   budget selector; R1 has not proved that selector.

## Technical verdict

`G4 AND THEREFORE G6 FAIL`. Retain the Formal Idea and lower theorem assets,
withhold Program approval, and do not promote the characterization to a
theorem from this reduction.

