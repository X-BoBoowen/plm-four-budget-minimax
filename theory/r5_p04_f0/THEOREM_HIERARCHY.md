# Frozen Theorem Hierarchy

Frozen before proof execution: 2026-08-11T20:14:49.2694710+08:00  
At freeze: all statements `UNPROVED`; proof status may be appended but statements may not be loosened.

## Main Scope–Specialization Theorem

**Statement.** Under A1--A12, changing Euclidean phi-balancing from global to scope `S` adds exactly the conditional routing operator `V_S`. For the finite affine soft-MoE objective, the symmetric solution is globally optimal in the objective-relevant quotient if and only if `lambda>=lambda_c=(2/mu)rho(M,V_S)`; for every finite `lambda<lambda_c` it is not even a local minimizer. The threshold includes singular `V_S`; when `0<rho<infinity`, its task-active onset-curvature multiplicity is the product of the top generalized-eigenspace dimension and `E-1`. Refining scope can only lower `lambda_c`. The generalized spectrum alone does not determine the post-threshold partial-versus-boundary minimizer because support/simplex geometry enters at higher order.

Quantifiers: every finite population satisfying A1--A12, every `E>=2`, `mu>0`, `lambda>=0`; extended-real threshold. Global at/above threshold; local descent and global nonoptimality below. Necessary and sufficient for symmetric global optimality, not for the complete nonzero phase diagram.

Falsifier: a legal instance with `lambda>=lambda_c` and lower objective than symmetry, or `lambda<lambda_c` where symmetry is local, or a scope refinement increasing `lambda_c`.

## T1 — Native Scope-Difference Structural Identity

For every square-integrable vector gate, finite scopes, unequal weights, and any fixed target `u`,

`L_S^sq-L_global^sq=E||E[g|S]-Eg||^2`.

If `S` is coarser than `T`, the increment is `E||E[g|T]-E[g|S]||^2`. Equality conditions are the vanishing of the displayed conditional-mean differences. Exact/global algebra; both necessary and sufficient equality claims.

Closest source: Chen et al.'s local-versus-global Jensen gap; proof dependency: conditional-expectation Pythagoras. Falsifier: any rational vector table violating the identity.

## T2 — Effective Task-Curvature and Exact Reduction

For every legal `K`, the unique ridge-optimal expert matrix is

`A_K=C K (K^T Sigma K+(mu/2)I_E)^{-1}`,

which automatically satisfies `A_K 1=0`. The exact reduced objective is

`Jbar_lambda(K)=E||Y||^2-Tr[C K (K^T Sigma K+(mu/2)I)^{-1}K^T C^T]+lambda Tr(K^T V_S K)`.

Its effective quadratic at zero is

`Q(K)=lambda Tr(K^T V_S K)-(2/mu)Tr(K^T M K)`.

Exact global reduction plus local Schur-complement consequence. Falsifier: direct differentiation or a rational scalar mismatch.

## T3 — Finite-Domain Critical-lambda Characterization

With `lambda_c=(2/mu)rho(M,V_S)`:

- if `lambda>=lambda_c`, `K=0` is a global minimizer of `Jbar`; equality is strict in every task-active direction, modulo `ker(V_S) intersect ker(M)`;
- if finite `lambda<lambda_c`, an arbitrarily small feasible rank-one gate contrast decreases the objective;
- if `lambda_c=+infinity`, no finite `lambda` stabilizes symmetry;
- if `0<rho<infinity` and the top generalized eigenspace has dimension `q`, the task-active zero-curvature space at the threshold has dimension `q(E-1)` before quotienting common null modes. If `rho=0`, there is no task-driven bifurcation.

Necessary and sufficient for symmetric global optimality; not a complete characterization of all nonzero minima. Falsifier: exact rational counterexample satisfying all assumptions.

## T4 — Scalar Two-Domain Corollary

For uniform `z in {-1,+1}`, `phi=y=z`, `E=2`, `K=(t/2,-t/2)`, `A=(a,-a)`, the model exactly reduces to

`(1-at)^2+mu a^2+(lambda/2)t^2`,

then to `mu/(t^2+mu)+(lambda/2)t^2`. It recovers `lambda_c=2/mu` and the frozen full/interior/collapsed scalar phase diagram. Exact/global.

## T5 — Higher-Order/Support-Geometry Failure Theorem

There exist two rational finite populations with identical `Sigma`, `V_S`, `M`, `mu`, `lambda`, generalized eigenvalues, and exact reduced scalar formula, but different simplex-feasible radii and therefore different interior-versus-boundary global minimizers. Thus the critical collapse boundary is spectrally exact, while a universal complete phase diagram from generalized eigenvalues alone is false.

Exact existential negative result. Falsifier: failure of the displayed rational pair after exact optimization.

## T6 — Scope-Selection Design Consequence

If `T` refines `S`, then `V_T succeq V_S` and

`rho(M,V_T)<=rho(M,V_S)`, hence `lambda_c(T)<=lambda_c(S)`.

Thus, at a fixed balancing coefficient, finer scopes weakly enlarge the symmetry-stable/collapsed regime; strictness requires a task-active direction whose conditional mean is newly resolved. Exact population consequence, not a training prescription.

## Dependency tree

`T1 -> V_S definition -> T2 exact elimination -> T3 resolvent/global threshold -> T4 scalar audit`  
`T2 + frozen rational grammar -> T5 limitation`  
`T1 + T3 -> T6 design consequence`  
`T1+T2+T3+T5+T6 -> Main theorem`.
