# Selected Envelope Repair: E2

## Authoritative formulation

The corrected regularity tuple is

\[
\rho=(B_0,B_{\mathcal G},v_-,v_+,c_{\rm rad}),
\quad B_0\ge3,\quad B_{\mathcal G}>0,\quad
0<v_-\le v_+,\quad c_{\rm rad}>0.
\]

Every admissible represented public pair satisfies, pointwise on the declared standard-Borel covariate space,

\[
\sup_{g\in\mathcal G_\mu\cup\mathcal G_\pi}|g(x)|\le B_{\mathcal G}
\quad\text{for all }x.
\]

Every supplied countable representation consists only of functions satisfying the same bound. This condition is fixed before `n`-sample data, law, and hard label. Constants may depend on `rho` and on no varying budget, class, or law.

## Exact proof constants and envelopes

| Object | Corrected deterministic envelope |
|---|---:|
| candidate `g` | `B_G` |
| difference `g-g'` | `2 B_G` |
| `J_mu`, with `|gamma|<=6` | `B_J=6B0+2B_G` |
| `pi_hat-pi_0` | `B_pi=B0+B_G` |
| `m0=E(Y|X)` | `B0` |
| `beta_hat pi_hat+mu_hat` | `4B_G` |
| fitted conditional-mean discrepancy | `B_all=B0+4B_G` |

These fixed envelopes justify dominated convergence, contraction, localized supremum range terms, fixed-comparator Bernstein, objective finiteness, and every layer-cake clipping constant.

## Lower-family rescaling

Set

\[
\lambda_\rho=\min\{1,192c_{\rm rad}/23,128B_{\mathcal G}\}.
\]

It is strictly positive for every fixed legal tuple. All occurrences of `lambda_rho` in P, O, M, and the final constant ledger use this same definition. Then:

- P: `gamma=lambda_rho s/256` and `kappa<=2gamma<=lambda_rho/128<=B_G`;
- O: `gamma=lambda_rho m_rho t/4<=lambda_rho/256<=B_G`;
- M: `gamma<=lambda_rho/256` and `eta<=lambda_rho/256`, both at most `B_G`;
- q and ab: public classes are `{0}`.

The target gaps keep exactly the same `P`, `O`, and `M` budget powers. Only positive constants indexed by the enlarged fixed tuple change.

## Uniformity statement

For every fixed legal `Gamma`, the corrected proof establishes

\[
\sup_{P\in\mathcal P(\Gamma)}
\mathbb E_P|\widehat\beta_\Gamma-\beta(P)|
\le C_\rho(q+X),
\]

where `C_rho` depends only on `(B0,B_G,v_-,v_+,c_rad)`. Taking the outer `sup_Gamma` therefore preserves the same constant. No pair-specific envelope remains hidden.

## Scientific classification

This is a theorem-field narrowing/completion. It does not alter the law-side envelopes, statistical target, observation model, minimax order, headline rate, O/P necessity, E/I/S split, or loss. It excludes public candidate classes with no envelope uniformly fixed in `rho`.

## Freeze within R1

Status: `SELECTED E2 — NO MIXING WITH E1 OR E3`. Any later attempt to replace this with clipping requires a new separately authorized proof of localized-complexity transfer.

