# T3 Proof Discrepancy Audit

## Frozen-clause comparison

| Audit item | Independent route | Frozen T3 | Discrepancy |
|---|---|---|---|
| Global `if` | convex weighted trace-norm lower envelope | resolvent domination | none |
| Global/local `only if` | rank-one factor Hessian/KKT failure | rank-one feasible descent | none |
| Equality | zero subgradient plus strict quadratic in `W` | global inequality includes equality | none |
| Task-active strictness | unique convex prediction, quotient gauges only | strict modulo joint null modes | none |
| Singular finite case | quotient polar with `V^{dagger/2}` | extended generalized quotient | none |
| Singular infinite case | dual polar infinite if `CP_N!=0` | task-active `ker(V)` | none |
| Finite experts | rank-one witness, `E>=2` | all `E>=2` | none |
| Rank restriction | irrelevant to sufficiency; rank one for necessity | implicit factor rank | none |
| Simplex | restriction for sufficiency; zero interior for necessity | same feasibility facts | none |
| Contrast | effective width `E-1` | `1_E^perp` | none |
| Invisible quotient | seminorm null predictions | joint `ker(V)`/`ker(M)` quotient | none |
| Multiplicity | tensor product `G_top tensor 1_E^perp` | `q(E-1)` | none |

## Important qualification

The independent proof does **not** show that the simplex-constrained induced
penalty equals a weighted nuclear norm globally. It needs only a universal
factor lower bound above threshold and a local rank-one feasible witness below
threshold. This qualification preserves T3 while removing any claim that
simplex geometry makes its zero threshold nonstandard.

## Terminal trigger check

- `T3 PROOF OR STATEMENT INVALID`: **not triggered**.
- Coefficient/orientation mismatch: **not found**.
- Unsupported rank or singular quantifier: **not found**.
- Standard induced-regularizer equivalence: **triggered at the mechanism
  level**, subject to the separately frozen literature and paper-floor gates.

