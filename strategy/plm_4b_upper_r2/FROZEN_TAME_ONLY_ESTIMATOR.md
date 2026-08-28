# Frozen TAME-Only Estimator

Freeze time: `2026-08-14T14:23:39.8232802+08:00`.

Status: `FROZEN / CANDIDATE / UNPROVED`.

## Public inputs

The estimator receives `2n` observations split as

\[
\mathcal D_1=\{(X_i,T_i,Y_i)\}_{i=1}^n,\qquad
\mathcal D_2=\{(X_i,T_i,Y_i)\}_{i=n+1}^{2n},
\]

the public reference classes `G_mu,G_pi`, budgets `(a,s,b,t)`, and the fixed
source regularity bound. It does not receive the true nuisances, realized
errors, near-best approximants, or candidate risks.

Write

\[
x=a+s,\quad y=b+t,\quad h_n=\sqrt{\log(en)/n},
\]

\[
\bar s=4(s\vee h_n),\qquad \bar t=4(t\vee h_n),
\qquad \eta=1/64,
\]

and set `tau_n=n^-8`.

## Source-compatible optimization convention

Every public class is supplied through the same optimization/query convention
implicitly required by the source's displayed `argmin` programs. Under the
rigorous version, the empirical losses and adversarial suprema are measurable
and a fixed public deterministic oracle returns a Borel `tau_n`-approximate
minimizer. The formal audit must separately state what remains true under
outer probability and whether this convention materially narrows the literal
set-valued Appendix class quantifier.

## Initial fits on `D_2`

The fixed oracle returns objective-value `tau_n`-approximate minimizers

\[
(\widehat\beta_0,\widehat\mu)\in[-3,3]\times G_\mu
\]

of

\[
n^{-1}\sum_{i=n+1}^{2n}(Y_i-\beta T_i-g(X_i))^2,
\]

and `hat_pi in G_pi` of

\[
n^{-1}\sum_{i=n+1}^{2n}(T_i-g(X_i))^2.
\]

No function-level clipping is applied: class membership is preserved.

## Deterministic branch and radius rule

- If `x<=y` and `bar_s<=eta`, run O.
- If `y<x` and `bar_t<=eta`, run R.
- Otherwise output the scalar zero.

The rule uses only `(n,a,s,b,t)` and frozen constants. A/D procedures and
scores are absent.

## Denominator-safe public tuning

For O define

\[
d_\pi=\min\{6,\,64(y+\bar s+n^{-4})\},\qquad
\lambda_O=(\bar s/d_\pi)^2.
\]

For R define

\[
d_{all}=\min\{18,\,64(x+y+\bar t+n^{-4})\},\qquad
\lambda_R=(\bar t/d_{all})^2.
\]

On an eligible cell the numerator and denominator in each ratio are strictly
positive, so neither tuning contains `0/0`. The caps 6 and 18 are the trivial
uniform bounds on the corresponding `L2` error and sum of three errors; their
validity is part of the proof audit.

## Frozen O procedure

Let

\[
\widetilde D_O=
\left\{n^{-1}\sum_{\ell=1}^n
T_\ell(T_\ell-\widehat\pi(X_\ell))\right\}\vee(2c)^{-1},
\]

and `tilde_a_i=(T_i-hat_pi(X_i))/tilde_D_O`. Define

\[
Q(a,\widetilde a)=n^{-1}\sum_i(a_i-\widetilde a_i)^2,
\]

\[
\Phi_\mu(f,\gamma,a)=
\left|n^{-1}\sum_i(\gamma T_i+f(X_i))a_i-\gamma\right|
-n^{-1}\sum_i f(X_i)^2.
\]

The public oracle returns a `tau_n`-approximate minimizer over `a in R^n` of

\[
\lambda_O Q(a,\widetilde a)
+\sup_{\gamma\in\mathbb R,\,f\in\partial G_\mu}
\Phi_\mu(f,\gamma,a).
\tag{O-program}
\]

If the infimum is not finite, set `hat_a=0`, exactly as the source fallback.
Then

\[
\widehat\beta_O=n^{-1}\sum_i(Y_i-\widehat\mu(X_i))\widehat a_i.
\]

## Frozen R procedure

Set `tilde_m_i=hat_beta_0 hat_pi(X_i)+hat_mu(X_i)` and

\[
\Phi_\pi(f,m)=
\left|n^{-1}\sum_{i=n+1}^{2n}Y_if(X_i)
-n^{-1}\sum_{i=1}^nm_if(X_i)\right|
-n^{-1}\sum_{i=1}^nf(X_i)^2.
\]

The public oracle returns a `tau_n`-approximate minimizer over `m in R^n` of

\[
\lambda_R n^{-1}\sum_i(m_i-\widetilde m_i)^2
+\sup_{f\in\partial G_\pi}\Phi_\pi(f,m).
\tag{R-program}
\]

Let

\[
\widetilde D_R=(2c)^{-1}\vee
n^{-1}\sum_i(T_i-\widehat\pi(X_i))^2,
\]

and

\[
\widehat\beta_R=\widetilde D_R^{-1}
n^{-1}\sum_i(Y_i-\widehat m_i)(T_i-\widehat\pi(X_i)).
\]

## Final scalar clipping

The selected O/R estimate, or the constant fallback, is clipped to `[-3,3]`.
No other clipping, branch amendment, denominator test, or post-data fallback
is permitted.

## Candidate fallback certificate frozen before proof

Put `delta=eta/4=1/256`. If a selected reference radius exceeds `eta`, then
either `h_n>delta` or its corresponding stochastic budget exceeds `delta`.
The elementary inequality `log(en)<=2 sqrt(n)` implies
`h_n^2<=2n^-1/2`; hence the first case makes `q=n^-1/2>delta^2/2`.

For O, if `s>delta`, either `t>=s/2`, giving
`(s wedge t)^2>=delta^2/4`, or `t<s/2`. Since `x<=y`, the latter implies
`b>s/2` and `s(b wedge s)>=delta^2/2`.

For R, if `t>delta`, either `s>=t/2`, giving
`(s wedge t)^2>=delta^2/4`, or `s<t/2`. Since `y<x`, the latter implies
`a>t/2` and `t(a wedge t)>=delta^2/2`.

Thus the zero fallback's loss at most three is bounded by a fixed universal
multiple of `L_star` on every fallback cell.

## Regression obligation

On the exact R1 singleton family, `x<=y`, `bar_s<=eta` for sufficiently
large `n`, and the estimator must route to O. D does not exist in this
definition.

