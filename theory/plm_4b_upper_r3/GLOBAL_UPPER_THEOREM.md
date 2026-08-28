# Global TAME-Only Upper Theorem Under M1

Status: `PROVED UNDER EXPLICIT POINTWISE-MEASURABLE/SEPARABLE RESTRICTION`.

For every fixed public M1 class pair, every legal budget tuple and every
`n>=1`, the frozen estimator is measurable and depends only on public inputs
and the data.

- On an O-safe cell, the O oracle theorem gives
  `E|hat_beta-beta0|<=K_exp(q+T_mu)`.
- On an R-safe cell, the R oracle theorem gives
  `E|hat_beta-beta0|<=K_exp(q+T_pi)`.
- On an unsafe cell, the unchanged finite fallback partition bounds the
  clipped zero loss by a fixed multiple of `q+X`.

The public selector satisfies `T_selected<=2W`, while the frozen algebra gives
`W<=24X`. Therefore

\[
\sup_{P\in\mathcal P_{M1}(F_\mu,F_\pi)}
E_P|\widehat\beta-\beta(P)|
\le (2K_{exp}+12K_\eta^2)\{q+W\}
\le48(2K_{exp}+12K_\eta^2)\{q+X\},
\tag{1}
\]

The displayed coefficient is a fixed arithmetic expression of frozen DAG
nodes, not a new selectable constant. It depends only on the fixed
regularity tuple and creates no backward DAG edge.

The estimator is fixed before `sup_P`; near-best approximants occur only in
the proof. No TAME theorem statement, A/D procedure, unknown error or
post-data output comparison appears in (1).

Equation (1) is not asserted for literal arbitrary nonseparable set-valued
classes because the measurable-interface equivalence gate fails.
