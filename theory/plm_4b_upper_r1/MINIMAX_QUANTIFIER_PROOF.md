# Minimax Quantifier Chain

## Required direction

For each public pair `(F_mu,F_pi)` admitted by the Appendix budgets, one must
construct a single estimator

\[
\widehat\theta_{F_\mu,F_\pi,a,s,b,t}
\]

that depends only on the `2n` tuples, the public class/witness descriptions,
the declared budgets, and fixed universal constants. If

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E_{P^{2n}}|\widehat\theta-\theta(P)|\le CL_\star
\tag{Q1}
\]

holds, then

\[
\inf_{\tilde\theta}\sup_P E|\tilde\theta-\theta(P)|
\le \sup_P E|\widehat\theta-\theta(P)|
\le CL_\star.
\]

Taking the outer supremum over class pairs preserves the bound because `C`
is universal. No interchange of `sup` and `inf` is needed.

## Forbidden dependencies checked

The frozen branch uses only `(n,a,s,b,t)`. The O/R initial-fit events are
proof events, not inputs. The efficient residuals and true `L2` errors are
not supplied to the learner. This part of the intended chain is correctly
oriented.

## Failure of the antecedent

For the singleton class pair in `BRANCH_SELECTION_LEMMA.md`, the exact frozen
estimator has

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}E|\widehat\theta-\theta(P)|\ge1,
\]

while `L_star ->0`. Thus (Q1) is false for the frozen estimator before any
outer class supremum is taken.

This fact does not lower-bound the `inf` over *all* estimators: a safe A
procedure can be used on the exhibited class. It shows only that the proposed
witness cannot establish the minimax upper.

## Measurability boundary

Even absent the branch counterexample, a formal chain also requires each
class-dependent estimator to be measurable. The existential witness `G` in
`H_n` is not accompanied by a measurable parameterization or learner. A
pointwise choice by the axiom of choice is not enough for the expectation in
(Q1). The public source does not resolve this issue.

## Verdict

`QUANTIFIER ORDER IS UNDERSTOOD, BUT THE REQUIRED UNIFORM ESTIMATOR BOUND IS FALSE FOR THE FROZEN ESTIMATOR`.

