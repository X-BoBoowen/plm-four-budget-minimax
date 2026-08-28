# Assumption Ledger

| ID | Assumption | Used for | Realism / removal boundary |
|---|---|---|---|
| A1 | finite-support population | exact conditional expectations and feasible polytope | first theorem gate; no finite-sample claim |
| A2 | positive, possibly unequal scope probabilities | conditional means | removes equal-domain restriction |
| A3 | observed centered router features, `E phi=0` | affine gate and exact global mean `u` | intercept can center features; scope label is not free input |
| A4 | centered targets, `E Y=0` | removes common expert intercept | a common unpenalized/regularized intercept can be optimized separately |
| A5 | `Sigma` positive definite | identifies `K=0` with no routing contrast and controls feasibility geometry | redundant feature directions can be quotiented; `V_S` may remain singular |
| A6 | affine soft gate remains in simplex on finite support | exact source-native soft probabilities | no hard top-k or softmax dynamics theorem |
| A7 | constant vector experts with contrast gauge | exact finite-dimensional elimination | valid intercept-only MoE; extension to input-dependent experts is unproved |
| A8 | squared task loss | closed-form ridge elimination | changing task loss is outside F0 and may destroy global resolvent argument |
| A9 | expert ridge `(mu/2)||A||^2`, `mu>0` | invertibility and finite task gain | ridge is explicit in scalar kernel; `mu=0` is singular and excluded |
| A10 | Euclidean phi-balancing, repository normalization | native scope penalty | exact source-backed member of phi family; not classic hard-soft LBL |
| A11 | population optimization | theorem semantics | no SGD, initialization, or estimation conclusion |
| A12 | no latent correct-expert labels | specialization definition | nonnegotiable; all order parameters are router-output moments |

## Singular-operator policy

`V_S` may be singular. No inverse is written on its kernel. A task-active vector in `ker(V_S)` makes `lambda_c=+infinity`: that scope is blind to a direction the task can exploit, so no finite balance weight stabilizes symmetry along it. If `ker(V_S) subseteq ker(M)`, the generalized eigenproblem is restricted to `range(V_S)`.

## Assumptions not made

No realizability, proper routing, known expert assignment, hard dispatch, domain-label access by the router, balanced domain mass, Gaussian input, training dynamics, capacity/throughput constraint, or large-model approximation is assumed.
