# Notation Index

The unique LaTeX definitions live in `macros.tex`; this file is an audit map,
not a second macro source.

| Symbol | Meaning | First definition |
|---|---|---|
| `D_1,D_2` | independent size-`n` sample halves | Section 2 |
| `X,T,Y` | covariate, treatment, outcome | Section 2 |
| `β_0` | scalar PLM target | Section 2 |
| `μ_0,π_0` | outcome and propensity nuisance functions | Section 2 |
| `u,ε` | treatment and outcome residuals | Section 2 |
| `G_μ,G_π` | public M1 reference classes | Section 2 |
| `(a,s)` | outcome approximation and stochastic budgets | Section 2 |
| `(b,t)` | propensity approximation and stochastic budgets | Section 2 |
| `m_M1` | expected absolute-error minimax risk | Definition 1 |
| `q_n` | parametric scale `n^{-1/2}` | Section 2 |
| `A,B` | `a+s^2`, `b+t^2` | Section 2 |
| `M` | common stochastic term `(s∧t)^2` | Section 2 |
| `O` | outcome-approximation/propensity-capacity term `t(a∧t)` | Section 2 |
| `P` | propensity-approximation/outcome-capacity term `s(b∧s)` | Section 2 |
| `X` (rate) | `AB+M+O+P`; distinguished typographically from covariate `X` by context | Section 2 |
| `x,y` | total public radii `a+s`, `b+t` | Section 3 |
| `T_μ,T_π` | O/R branch targets | Section 3 |
| `V,W` | four-way and O/R rate envelopes | Section 3 |
| `H_μ,H_π` | empirical discrepancy functionals | Section 5 |
| `τ_n` | Borel approximate-minimization tolerance `n^{-12}` | Section 2 |
| `K_*` | fixed symbolic proof constants | Appendix I |

Audit result: budget coordinates keep the order `(a,s,b,t)` throughout;
`O` and `P` are never exchanged by a symmetry assertion; comparison
constants depend only on the fixed regularity tuple.
