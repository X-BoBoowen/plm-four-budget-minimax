# Quantifier Audit

## Frozen minimax order

\[
\sup_{F_\mu,F_\pi}\inf_{\widehat\theta}
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E_{P^{2n}}|\widehat\theta-\beta(P)|.
\]

The estimator sees the selected public classes and all four budget bounds but
not the true nuisances, latent Walsh coordinate, sign, or label.

## Lower-bound embedding

- Each orientation fixes one public class pair before applying the estimator
  infimum.
- Both fuzzy priors are supported inside that same class pair.
- The coordinate and sign are drawn once for the entire sample, as required
  for the mixture second moment.
- The supremum over distributions dominates the Bayes average for every
  estimator; the estimator infimum is taken only afterward.
- The source, O, and P lower bounds may choose different class pairs because
  each lower-bounds the same outer-supremum minimax number.
- Their combination is `max -> sum/3`; priors are never added.

## Upper-bound embedding

The class-aware estimator is legal under `sup_F inf_estimator`. Branch and
tuning selection use only public budgets. Bounds are uniform in every legal
class pair after the constant-radius repair. Tail integration and clipping
occur before taking the class supremum.

## Zero and nonattained budgets

All four budgets are upper bounds. A class with actual approximation or
stochastic error smaller than its declared budget is admissible. Near-best
approximants suffice; exact attainment is never required. All zero faces are
proved directly without a ratio involving the zero coordinate.

## Verdict

No `sup/inf`, public-access, common-family, or unused-budget reversal remains.

