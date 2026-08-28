# Notation

| Symbol | Meaning |
|---|---|
| `E` | number of experts, at least two |
| `m` | number of balance-scope/domain cells |
| `X` | finite-support observed input |
| `Z` or `S` | declared finite scope variable; not automatically a router input |
| `q_s` | positive probability of scope cell `s` |
| `phi(X) in R^r` | declared observable router feature |
| `Y in R^d` | target vector |
| `u=1_E/E` | uniform routing target |
| `K in R^{r x E}` | affine soft-gate contrast matrix |
| `A in R^{d x E}` | expert-output matrix |
| `g_K(X)=u+K^T phi(X)` | soft gate |
| `K 1_E=0` | simplex-tangent/gauge constraint |
| `A 1_E=0` | contrast-expert gauge |
| `Sigma=E[phi phi^T]` | total feature covariance |
| `m_S=E[phi|S]` | conditional feature mean |
| `V_S=E[m_S m_S^T]` | scope/conditional-mean covariance |
| `C=E[Y phi^T]` | target-feature cross moment |
| `M=C^T C` | task-signal curvature operator |
| `C_K=K^T Sigma K` | routed-feature covariance |
| `B_K=C K` | target/routed-feature cross moment |
| `mu>0` | expert ridge coefficient in `(mu/2)||A||_F^2` |
| `lambda>=0` | coefficient of the repository-normalized scope loss |
| `rho(M,V)` | largest extended generalized Rayleigh quotient |
| `lambda_c=(2/mu)rho(M,V_S)` | critical collapse multiplier |
| `Kcal` | simplex-feasible gate-parameter polytope |

All matrices are real. `A preceq B` denotes Loewner order. `dagger` denotes the Moore–Penrose inverse only when an explicit range condition is stated.
