# Formal Definitions

Status: frozen finite-domain setting before proof execution

## 1. Finite population

Let `X` have finite support `{x_1,...,x_N}` with rational or real probabilities `pi_j>0`. Let `S=Z(X) in {1,...,m}` be a declared aggregation-scope variable with `q_s=P(S=s)>0`. The router receives the declared feature `phi(X) in R^r`; `S` is not a router input unless it is already encoded in `phi`. Let `Y=y(X) in R^d`.

Centering is imposed: `E phi=0` and `E Y=0`. Define

`Sigma=E[phi phi^T]`, `C=E[Y phi^T]`, `M=C^T C`,

and

`V_S=E[E[phi|S] E[phi|S]^T]`.

The law of total covariance gives `0 preceq V_S preceq Sigma`.

## 2. Soft gate and feasible tangent

For `E>=2`, let `u=1_E/E` and

`g_K(x)=u+K^T phi(x)`, `K in R^{r x E}`, `K1_E=0`.

The legal set is

`Kcal={K: K1_E=0 and u+K^T phi(x_j)>=0 componentwise for every j}`.

Because `u` is interior and the support is finite, every tangent direction admits a sufficiently small nonzero feasible step. `Sigma` is assumed positive definite, so the support spans router-feature space and `Kcal` is bounded modulo redundant inequalities.

## 3. Experts and prediction

Expert `e` outputs a learned vector `a_e in R^d`; collect columns in `A`. The MoE prediction is

`f_{A,K}(x)=A g_K(x)`.

Under centering, the optimal common expert component is zero. We fix the equivalent contrast gauge `A1_E=0`; then `A u=0` and

`f_{A,K}(x)=A K^T phi(x)`.

Constant experts are linear experts on an augmented constant feature. No expert assignment or correct-expert label is supplied.

## 4. Native task-plus-balance objective

For `mu>0` and `lambda>=0`,

`J_lambda(A,K)=E||Y-AK^T phi||^2 +(mu/2)||A||_F^2 + lambda Tr(K^T V_S K)`.

The last term equals `lambda L_S^sq(g_K)` because `Eg_K=u`; it is exactly the scope-local Euclidean phi-balancing objective after the factor/additive-constant convention in the native ledger.

The symmetric solution is `(A,K)=(0,0)` and has value `E||Y||^2`.

## 5. Specialization order parameters

Three observable, non-circular quantities are separated:

- total routing contrast: `Spec_tot(K)=E||g_K-Eg_K||^2=Tr(K^T Sigma K)`;
- scope-resolved contrast: `Spec_S(K)=E||E[g_K|S]-Eg_K||^2=Tr(K^T V_S K)`;
- task-aligned routing signal: `Spec_task(K)=Tr(K^T M K)=||C K||_F^2`.

No specialization means `K=0` (equivalently `Spec_tot=0` because `Sigma` is positive definite). Scope blindness means `Spec_S=0`, which need not imply no token-level routing variation.

`K` is boundary/full in the finite affine gate class if at least one support atom has a zero gate coordinate and `K` lies on the boundary of `Kcal`; it is partial/interior if `K!=0` and every gate coordinate is strictly positive. These labels describe gate-polytope geometry, not proper routing.

## 6. Equivalences

Expert permutations act by `(A,K)->(A P,P^T? )`: with columns, `(A,K)->(A P,K P)` for a permutation matrix `P`, leaving predictions and objectives invariant because `Pu=u`. The constraints `A1=K1=0` remove common-column gauge but not permutations.

When both `V_S v=0` and `M v=0`, gate perturbations in feature direction `v` are objective-invisible after expert elimination. Global-collapse claims are stated in the quotient by these null directions; the literal existence of irrelevant nonuniform gates is not called learned specialization.

## 7. Extended generalized curvature

For PSD `M,V`, define

`rho(M,V)=sup{v^T M v / v^T V v : v^T V v>0}`.

If there is `v in ker(V)` with `v^T M v>0`, set `rho=+infinity`. For PSD `M`, finiteness is equivalent to `ker(V) subseteq ker(M)`, equivalently `range(M) subseteq range(V)`, and then

`rho=lambda_max(V^{dagger/2} M V^{dagger/2})` on `range(V)`.

The critical value is `lambda_c=(2/mu)rho(M,V_S)`, with the extended-real convention.

## 8. Local and global notions

Local minimality is relative to `Kcal` and the contrast-expert linear subspace. Global minimality is over all legal `(A,K)`. A curvature sign proves only local descent/non-descent unless an additional exact inequality is supplied. The global theorem below relies on a matrix-resolvent domination, not on Hessian stability alone.
