# Constant Dependency DAG

## Verdict

The proposed numerical tuning `K_lambda=1`, `K_d=8`, and
`vartheta_rho=(B_0+B_G)/8` is sufficient, but only after replacing the
Candidate's generic “take a finite maximum” sentence by the acyclic order
below. The consultant's simple `L_pi,L_mu` values are valid when
`K_sq` is defined as the **post-rescaling** square-process constant. No
downstream proof constant is permitted to retune the estimator.

## Capital/lowercase separation

- `c_rad>0` is a model-field component of fixed `rho`. It appears in the
  public localized-complexity assumption and may be arbitrarily small but
  fixed.
- `C_rad=C_rad(rho)` is a proof/estimator radius-inflation constant. It is
  derived from primitive concentration constants and may diverge as
  `c_rad` tends to zero. It is not a model assumption and is never substituted
  for lowercase `c_rad`.

## Primitive nodes

Let

\[
 B_\pi=B_0+B_{\mathcal G},\qquad
 B_{\rm all}=B_0+4B_{\mathcal G},\qquad
 C_f=1+\frac{B_0}{\sqrt{v_-}}.
\]

The exact joint-class geometry gives
`|gamma|<=R/sqrt(v_-)` and `||f||_2<=C_f R`. From (A.1),

\[
 \mathfrak R_n(R;\mathcal J_\mu)
 \le \left\{\frac{B_0}{\sqrt{v_-}}h_n
       +3c_{\rm rad}C_f s\right\}R.
\]

Thus the explicit primitive joint-radius coefficient

\[
 C_J:=1+3C_f+\frac{B_0}{c_{\rm rad}\sqrt{v_-}}
\]

satisfies the localized-process premise with
`r_{0,mu}=C_J(s vee h_n)`. This definition uses only fixed `rho` and does
not involve `C_rad` or any estimator tuning.

Let `K_{1,*}` be the maximum of the localized-process lemma's primitive
radius constants for the following pre-enumerated calls: the two public
difference classes on both sample halves, their square processes, their
bounded multiplier processes, and the countable joint class
`J_mu` with its outcome-noise and square processes. Each envelope and
multiplier bound is an explicit function of `rho`; the list is fixed before
budgets, pair, law, or data. This finite primitive maximum is not a posterior
retuning.

Define

\[
 C_{\rm rad}:=1+K_{1,*}(1+C_J).
\]

Then every ordinary or joint base-radius term in the process lemma is bounded
by `bar s=C_rad(s vee h_n)` or `bar t=C_rad(t vee h_n)` as appropriate.

Let `K_sq` be the maximum **after that rescaling** of the square-process
coefficients in

\[
 |(P_j-P)f^2|\le K_{\rm sq}
 \{\Delta_r\|f\|_2+\Delta_r^2\},
\]

where `Delta_r` is respectively `bar s+w_z` or `bar t+w_z`. Put

\[
 c_{\rm sq}:=K_{\rm sq}+\sqrt{K_{\rm sq}}.
\]

These are also primitive proof constants and do not depend on estimator
tuning.

## Frozen estimator nodes

After the primitive nodes, freeze once and for all

\[
 K_\lambda:=1,\qquad K_d:=8,\qquad
 \vartheta_\rho:=\frac{B_\pi}{8},\qquad
 \delta_\rho:=\frac{\vartheta_\rho}{C_{\rm rad}}.
\]

All four are fixed before `n,(a,s,b,t),Gamma,P`, and data. Because
`B_pi>0`, `C_rad<infinity`, and fixed `c_rad>0`, both
`vartheta_rho` and `delta_rho` are strictly positive.

On an O-safe cell, `r=bar s<=vartheta_rho`, and on an R-safe cell,
`r=bar t<=vartheta_rho`. Hence

\[
 d\ge8r,\qquad 0<\lambda=(r/d)^2\le1/64<1/16,
 \qquad \sqrt{\tau_n/\lambda}=\rho_n d/r.
\]

The same `vartheta_rho` works for R because `B_all>=B_pi`.

No line of B.12--B.30 requires `K_d` to exceed 8. Its only lower-bound uses
are `d>=K_d r` and `lambda<=1/16`; its upper-bound use is
`d<=K_d(base radius)`. Thus `K_d=8` is sufficient and need not be replaced
by a larger `rho`-dependent tuning.

## Downstream proof-only nodes

The source population bounds define `K_5(rho)` and `K_6(rho)` after
`C_rad` is fixed. Define

\[
 L_\pi=K_5+c_{\rm sq}+B_\pi+2,\qquad
 L_\mu=K_6+c_{\rm sq}+B_\pi+2.
\]

Then define, in order,

\[
 C_u=\frac2{v_-}+\frac{4B_0^2}{v_-^2},
\]

\[
 K_8^*=C_u\max\left\{1,L_\pi,
                    \frac{L_\pi(1+C_{\rm rad})}{8}\right\},
\]

\[
 L_R=(B_{\mathcal G}+1)L_\mu(1+C_{\rm rad})+3L_\pi,
 \qquad K_m^*=1+L_R.
\]

The objective/calibration constants `K_7,...,K_13`, denominator constants,
and the expectation constants `C_O,C_R` are then obtained from the already
frozen tuning and the displayed proof constants. They may depend on all
earlier nodes but have no edge back to `C_rad,K_lambda,K_d,vartheta_rho`, or
`delta_rho`.

With `p_rho=v_-/B_0^2`, the exceptional zero-treatment contribution is
absorbed by

\[
 C_O^\dagger=C_O+\frac3{\sqrt{2e p_\rho}},
\]

and a valid final upper constant is

\[
 C_\rho^{\rm new}=\max\{48C_O^\dagger,48C_R,
                         12\delta_\rho^{-2}\}.
\]

## Directed graph

```text
rho
 |- B_pi, B_all, C_f, p_rho
 |- C_J
 |- primitive localized-process constants K_{1,*}, K_sq
 |    \-> C_rad
 |         \-> bar s, bar t
 |         \-> K_5,K_6 -> L_pi,L_mu
 |         \-> delta_rho
 |- K_lambda=1, K_d=8, vartheta_rho=B_pi/8
 |    \-> d_pi,d_all,lambda_O,lambda_R
 L_pi,L_mu,tuning -> K_8^*,K_m^* -> K_7,...,K_13,C_O,C_R
 p_rho,C_O -> C_O^dagger
 C_O^dagger,C_R,delta_rho -> C_rho^new
```

There is no directed cycle.

## Historical asset boundary

Round R3 contains an older frozen `eta` and a different symbolic DAG based on
`B_pi=2B_0`, `B_all=6B_0`, and an older `c_rad>=1` field. It was not imported
as a definition into Candidate-C6-R1, whose current field includes separate
`B_G` and all fixed `c_rad>0`. It therefore cannot bind the free `eta` in the
current source or supersede this validation.

