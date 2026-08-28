# Frozen O Estimator

Freeze time: `2026-08-23T16:28:23.0110761+08:00`.

Status: `FROZEN IMPORT FROM R3 / UNPROVED AT FREEZE`.

## Public inputs and constants

The learner receives the split `D1,D2`, public M1 representations of
`G_mu,G_pi`, budgets `(a,s,b,t)`, `n`, and the fixed tuple
`(B0,v_-,v_+,c_rad)`.  Put

\[
x=a+s,\quad y=b+t,\quad h_n=\sqrt{\log(en)/n},
\]

\[
\bar s=C_{rad}(s\vee h_n),\quad
\bar t=C_{rad}(t\vee h_n),\quad
\rho_n=n^{-6},\quad \tau_n=n^{-12},
\]

\[
B_\pi=2B_0,\qquad
d_\pi=\min\{B_\pi,K_d(y+\bar s+\rho_n)\},\qquad
\lambda_O=K_\lambda(\bar s/d_\pi)^2.
\]

All capital constants and `eta` are exactly the nodes of the frozen R3
constant DAG.

## Initial fits on D2

Using the public countable M1 enumerations, choose the first candidates within
`tau_n` of the enumerated empirical infima:

\[
\widehat\pi\approx\arg\min_{g\in G_\pi}P_{n,2}(T-g(X))^2,
\]

\[
(\widehat\beta_0,\widehat\mu)
\approx\arg\min_{\beta\in[-3,3],\,g\in G_\mu}
P_{n,2}(Y-\beta T-g(X))^2.
\]

The scalar enumeration is the frozen enumeration of
`Q intersect [-3,3]`; there is no projection outside the public classes.

## D1 initialization and objective

Let

\[
\widetilde D_O=(v_-/2)\vee
P_{n,1}\{T(T-\widehat\pi(X))\},\qquad
\widetilde a_i={T_i-\widehat\pi(X_i)\over\widetilde D_O}.
\]

For `f in Delta G_mu`, `gamma in R`, and `a in R^n`, define

\[
\Phi_\mu(f,\gamma,a)
=\left|P_{n,1}\{(\gamma T+f(X))a\}-\gamma\right|
-P_{n,1}f^2,
\]

\[
H_\mu(a)=\sup_{\gamma\in\mathbb R,\,f\in\Delta G_\mu}
\Phi_\mu(f,\gamma,a),
\]

\[
F_O(a)=\lambda_O\|a-\widetilde a\|_n^2+H_\mu(a).
\]

The frozen M1 finite-dimensional oracle returns the first enumerated
`tau_n`-approximate minimizer of `F_O` on the exact normalization hyperplane.
If that hyperplane is empty or the infimum is not finite, it returns the
registered zero output.

## Branch, output, fallback, and clipping

- Run O exactly when `x<=y` and `bar_s<=eta`; equality belongs to O.
- Safe-boundary equality `bar_s=eta` is eligible.
- Otherwise the global R3 public rule applies, but K2 analyzes only the O
  cell.
- Before clipping, output
  \[
  \widehat\beta_O^{raw}=P_{n,1}\{(Y-\widehat\mu(X))\widehat a\}.
  \]
- If `T_1=...=T_n=0` or the registered optimization failure occurs, the raw
  output is zero.
- The returned O estimate is
  `clip_[−3,3](hat beta_O^raw)`.

No symbol in this file may be retuned in K2.

