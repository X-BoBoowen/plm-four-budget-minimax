# Constructive Proof Attempts

Status: completed for T1--T6 under frozen A1--A12. No claim beyond the frozen hierarchy is proved.

## T1 / B1-general: exact scope difference

Let `G_S=E[g|S]` and `bar g=Eg`. Pointwise,

`G_S-u=(G_S-bar g)+(bar g-u)`.

After squaring and averaging, the cross term vanishes because `E[G_S-bar g]=0`. Hence

`E||G_S-u||^2=E||G_S-bar g||^2+||bar g-u||^2`.

This proves the scope-minus-global identity for any fixed, uniform or nonuniform target `u`, arbitrary finite scope, unequal cell weights, vector gate, and `E>=2`. Equality of scope and global objectives holds iff `G_S=bar g` almost surely.

If `sigma(S) subseteq sigma(T)`, write

`E[g|T]-bar g=(E[g|S]-bar g)+(E[g|T]-E[g|S])`.

The two terms are orthogonal in `L2` because the conditional expectation of the second given `S` is zero. Therefore

`D_T-D_S=E||E[g|T]-E[g|S]||^2`.

Equality holds iff `E[g|T]=E[g|S]` almost surely. This is the complete B1-general proof.

## T2 / B2-general step 1: eliminate experts exactly

Fix a legal `K` and set `X_K=K^T phi`,

`S_K=E[X_K X_K^T]=K^T Sigma K`, `B_K=E[Y X_K^T]=C K`, and `c=mu/2`.

Expanding the task and ridge terms gives

`E||Y||^2 -2 Tr(A B_K^T)+Tr(A S_K A^T)+c||A||_F^2`.

The normal equation is

`A(S_K+cI)=B_K`.

Since `c>0`, the bracket is positive definite and

`A_K=B_K(S_K+cI)^{-1}`

is unique. Moreover, `S_K 1=0` and `B_K 1=0`; hence `(S_K+cI)^{-1}1=c^{-1}1` and `A_K1=0`, so the constrained contrast gauge introduces no relaxation.

Completing the square independently gives the exact reduced objective

`Jbar(K)=E||Y||^2-Tr[B_K(S_K+cI)^{-1}B_K^T]+lambda Tr(K^T V_S K)`.

No Taylor approximation has entered.

## T2 / B2-general step 2: effective curvature

Because `S_K=O(||K||^2)` and `B_K=O(||K||)`, the resolvent expansion at zero is

`(S_K+cI)^{-1}=c^{-1}I-c^{-2}S_K+O(||K||^4)`.

Thus

`Jbar(K)-Jbar(0)=lambda Tr(K^T V_S K)-c^{-1}Tr(K^T M K)+O(||K||^4)`

with `M=C^T C` and `c^{-1}=2/mu`. An independent direct Schur calculation on the joint quadratic form

`c||A||^2-2<A,C K>+lambda Tr(K^T V_S K)`

gives the same effective gate form after minimizing `A`: `lambda V_S-(2/mu)M`. This fixes the sign and avoids an unjustified pseudoinverse.

## T3: exact global critical-lambda theorem

### Sufficiency at and above the threshold

For every PSD `S_K`,

`(S_K+cI)^{-1} preceq c^{-1}I`.

Therefore the exact task gain obeys

`Tr[B_K(S_K+cI)^{-1}B_K^T] <= c^{-1}Tr(B_K^T B_K)=c^{-1}Tr(K^T M K)`.

When `rho=rho(M,V_S)<infinity`, the extended Rayleigh definition is equivalent to `M preceq rho V_S`. If `lambda>=c^{-1}rho`, then

`Jbar(K)-Jbar(0) >= lambda Tr(K^T V_S K)-c^{-1}Tr(K^T M K) >=0`

for every feasible `K`. Hence symmetry is globally optimal. This is the nonlocal step that a textbook Hessian test does not supply.

At equality, the resolvent inequality is strict in any task-active direction. Indeed, `Sigma` positive definite implies `ker(S_K)=ker(K)`, so `range(B_K^T) subseteq range(S_K)`. On the positive range of `S_K`, `(S_K+cI)^{-1} prec c^{-1}I`. If `B_K!=0`, the task-gain inequality is strict. Equality away from `K=0` can therefore occur only in the declared objective-invisible set with `B_K=0` and `V_S K=0`.

### Necessity and descent below the threshold

If finite `lambda<c^{-1}rho`, choose `v` with

`c^{-1}v^T M v > lambda v^T V_S v`.

If `rho=infinity`, for every finite `lambda` choose a task-active `v in ker(V_S)`. Let `w in R^E` be nonzero with `w^T1=0`, and set `K_t=t v w^T`. Since `u` is an interior simplex point and the support is finite, `K_t` is feasible for all sufficiently small `|t|`. The effective expansion is

`Jbar(K_t)-Jbar(0)=t^2||w||^2[lambda v^T V_S v-c^{-1}v^T M v]+O(t^4)<0`

for sufficiently small nonzero `t`. Symmetry is not a local minimizer and therefore not global.

Combining the two directions proves the necessary-and-sufficient threshold

`lambda_c=(2/mu)rho(M,V_S)`.

### Singular operator and multiplicity

For PSD `M`, `rho<infinity` iff `ker(V_S) subseteq ker(M)`; otherwise the blind task-active direction above yields `rho=infinity`. When `0<rho<infinity`, the task-active feature-space zero curvature at `lambda_c` is the top generalized eigenspace of `(M,V_S)`. Tensoring with the expert contrast space `1^perp` gives task-active curvature multiplicity `q(E-1)` when that eigenspace has dimension `q`. This counts onset directions, not nonlinear solution branches. If `rho=0`, then `M=0` on the relevant quotient and there is no task-driven bifurcation.

## T4: exact scalar reduction

Take uniform `z in {-1,+1}`, `phi=y=z`, `E=2`,

`K=(t/2,-t/2)`, `A=(a,-a)`.

Then `AK^T z=atz`, `(mu/2)||A||^2=mu a^2`, and `Tr(K^T V K)=t^2/2`. The objective is

`(1-at)^2+mu a^2+(lambda/2)t^2`.

The unique expert optimum is `a=t/(t^2+mu)`, giving exactly

`F_lambda(t)=mu/(t^2+mu)+(lambda/2)t^2`.

Here `Sigma=V=M=1`, so T3 gives `lambda_c=2/mu`, exactly the frozen collapse boundary. Differentiating in `x=t^2 in [0,1]` recovers the frozen full/interior/collapsed characterization; no normalization changed.

## T5: exact limitation of the spectral phase diagram

Set `mu=1`, `lambda=8/9`, `y=phi`, one scope cell per support atom, and use the two-expert scalar gate. Compare:

- A: `phi in {-1,+1}` with weights `(1/2,1/2)`;
- B: `phi in {-2,0,+2}` with weights `(1/8,3/4,1/8)`.

Both have `E phi=E y=0` and `Sigma=V=M=1`; hence all generalized-curvature data and `lambda_c=2` coincide. Both reduce to

`F(x)=1/(1+x)+(4/9)x`, `x=t^2`.

But simplex feasibility is `x in [0,1]` for A and `x in [0,1/4]` for B. Since

`F'(x)=-1/(1+x)^2+4/9`, `F''(x)=2/(1+x)^3>0`,

the unique unconstrained minimum is `x=1/2`. It is an interior global minimizer for A, while B is strictly decreasing through `x=1/4` and has its unique minimum at the boundary `x=1/4`. This proves T5 exactly. It does not attack the common collapse threshold.

## T6: refinement design consequence

From T1 applied to the feature vector,

`V_T-V_S=E[(E[phi|T]-E[phi|S])(E[phi|T]-E[phi|S])^T] succeq0`.

If `M preceq rho(M,V_S)V_S`, then also `M preceq rho(M,V_S)V_T`; the extended quotient therefore satisfies `rho(M,V_T)<=rho(M,V_S)`. The infinite case is automatic. Multiplying by `2/mu` proves `lambda_c(T)<=lambda_c(S)`.

## Failed or bounded routes

- F-B did not yield a variance operator; an exact negative cross-covariance witness blocks monotonicity and hard dispatch adds a third bridge.
- F-C alone yielded only the effective Hessian. It became nonroutine only after the exact F-A resolvent supplied global sufficiency.
- A universal spectral classification of all nonzero phases failed by T5. The theorem was not repaired; its frozen scope already separated the collapse threshold from post-threshold geometry.
