# Restricted R-Branch Oracle-Proof Attempt

Status: `DETAILED REDUCTION; INDEPENDENT NUMERICAL PROOF NOT CLOSED`.

## Eligible setting and cross-sample structure

Assume `y<x`, `bar_t<=eta`, and the frozen initial-fit event

\[
\|\widehat\mu-\mu_0\|_2+
\|\widehat\pi-\pi_0\|_2+
|\widehat\beta_0-\beta_0|\le d_{all}.
\tag{R1}
\]

Let

\[
m_0(x)=E[Y|X=x]=\beta_0\pi_0(x)+\mu_0(x),
\quad \xi=Y-m_0(X)=\beta_0u+\epsilon.
\]

The optimized vector `hat_m` uses all of `D2` and only the covariates from
`D1`. Conditional on `(D2,X_1,...,X_n)`, the variables
`u_i(m0(X_i)-hat_m_i)` remain independent and mean zero.

## Oracle objective comparison

For

\[
H_\pi(m)=\sup_{f\in\partial G_\pi}\Phi_\pi(f,m),
\]

two-sample HCS multiplier inequalities for `xi f` and `m0 f`, followed by
norm comparison and Young's inequality, give

\[
H_\pi(m_0(X_{1:n}))\le C\bar t^2.
\tag{R2}
\]

The frozen initial vector
`tilde_m=hat_beta_0 hat_pi+hat_mu` obeys

\[
\|\widetilde m-m_0\|_n
\le C\{d_{all}+\sqrt{z/n}\}.
\tag{R3}
\]

The approximate objective comparison gives

\[
\lambda_R\|\widehat m-\widetilde m\|_n^2+H_\pi(\widehat m)
\le
\lambda_R\|m_0-\widetilde m\|_n^2+C\bar t^2+\tau_n.
\tag{R4}
\]

Thus

\[
\|\widehat m-m_0\|_n
\le C\{d_{all}+\sqrt{z/n}+\sqrt{\tau_n/\lambda_R}\},
\tag{R5}
\]

and

\[
H_\pi(\widehat m)
\le C\{\bar t^2+\lambda_R z/n+\tau_n\}.
\tag{R6}
\]

As in O, the tuning cap gives
`sqrt(tau_n/lambda_R)=O(n^-7/2)`.

## Instance-dependent calibration

For every `f in partial G_pi`, add and subtract the D2 outcome moment in the
definition of `Phi_pi`. Using (R2), (R6), and the two-sample HCS event yields

\[
|P_{n,1}\{(m_0-\widehat m)f\}|
\le C\{\|f\|_2^2+\bar t^2+\lambda_Rd_{all}^2+z/n+\tau_n\}.
\tag{R7}
\]

This is the non-symmetric R calibration step; it is not obtained by swapping
the nuisance names in O.

## Denominator and error expansion

Conditional on `D2`, bounded Bernstein gives

\[
P_{n,1}(T-\widehat\pi)^2
=E[u^2]+\|\widehat\pi-\pi_0\|_2^2+O_P(\sqrt{z/n}),
\tag{R8}
\]

because the cross term has conditional mean zero. On its good event this is
at least `(2c)^-1`; off it, the frozen truncation and final clipping control
the loss.

With a near-best `g_pi`, expand the numerator around `m0`, `pi0`, and the
influence average. The terms are:

1. denominator perturbation times `P_n epsilon u`;
2. `P_n(m0-hat_m)u`, controlled conditionally by (R5);
3. squared propensity error and the two centered cross terms;
4. `P_n(m0-hat_m)(pi0-g_pi)`, controlled by Cauchy--Schwarz;
5. `P_n(m0-hat_m)(g_pi-hat_pi)`, controlled by (R7).

Substitution gives the qualitative inequality

\[
|\widehat\beta_R-\beta_0-\widehat\phi_{PLM}|
\le C\{b d_{all}+y^2+\bar t^2
+(b+d_{all})\sqrt{z/n}+z/n\}.
\tag{R9}
\]

Since `y<x`, the frozen budget algebra reduces (R9) to
`C(T_pi+q+tail_z)`.

## First unresolved publication-grade implication

As in O, the proof has not expanded the suppressed source-regularity
constants far enough to certify that the frozen numerical choice
`d_all=min{18,64(x+y+bar_t+n^-4)}` dominates all three initial errors and the
two-sample empirical bounds simultaneously. The R derivation additionally
needs one common explicit constant for (R2), (R3), (R7), and (R8). The source
states these only for the same-class Theorem 2.1 proof with `poly(c)` notation.

No new statistical assumption is identified at this point, but the exact
frozen estimator has not received a complete independent constant-level
proof. Retuning after observing the gap is forbidden.

## Disposition

`R LAYER S PASSES; R LAYER I REMAINS UNFINISHED AT EXPLICIT UNIFORM CONSTANT CLOSURE`.

