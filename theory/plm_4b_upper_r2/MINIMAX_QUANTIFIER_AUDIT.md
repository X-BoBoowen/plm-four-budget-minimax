# Minimax Quantifier Audit

## Required chain

For every fixed public class/witness pair and budget tuple, the frozen
estimator depends only on its `2n` observations, public classes, budgets, and
source constants. If its distribution-uniform risk bound held, then

\[
\inf_{\widetilde\beta}\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E_P|\widetilde\beta-\beta(P)|
\le
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E_P|\widehat\beta-\beta(P)|.
\]

Taking the outer supremum over class pairs preserves a universal right-hand
side. No `sup/inf` exchange is used.

## Information audit

- The branch uses only `x,y` and the declared radii.
- Radius validity uses only budgets and `n`.
- Near-best `g_mu,g_pi` appear only in analysis.
- No realized nuisance error, true distribution, empirical risk comparison,
  A/D score, or candidate output is used.
- The R cross-sample weights preserve the conditional mean-zero relation.

## Measurability boundary

Under the frozen source-compatible oracle convention the estimator is Borel
measurable. Under a literal arbitrary set-valued class without a measurable
oracle, the source's own displayed argmins and the R2 estimator are not
automatically defined. Outer probability controls suprema but is not itself a
measurable selector theorem.

## Verdict

The quantifier direction and public-information interface pass conditionally.
The antecedent branch risk bound remains unproved at Layer I, so the minimax
upper cannot be promoted.

