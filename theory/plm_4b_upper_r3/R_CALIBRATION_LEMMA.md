# Separate-Reference-Class R Calibration Lemma

Status: `PROVED UNDER FROZEN M1`.

Assume the R-safe cell and `E0`. Let

\[
m_0(X)=E[Y|X]=\beta_0\pi_0(X)+\mu_0(X),
\quad \xi=Y-m_0(X).
\]

Condition throughout on `D2` and on the first-half covariates. The optimized
vector `hat_m` depends on these objects but not on first-half treatments or
outcomes. Hence `u_i(m0(X_i)-hat_m_i)` and the required conditional-noise
terms retain mean zero and conditional independence.

## Comparator

The two-sample symmetrization bound C03, once for `P_{n,2}Yf-Pm0f` and once
for `P_{n,1}m0f-Pm0f`, followed by C02 and the fixed inequality
`2uv<=u^2/2+2v^2`, gives

\[
H_\pi(m_0(X_{1:n}))\le K_{cmp}\bar t^2.
\tag{1}
\]

The initial vector
`tilde_m=hat_beta_0 hat_pi+hat_mu` satisfies, by direct expansion and the
initial-fit lemma,

\[
\|\widetilde m-m_0\|_n
\le K_{cmp}\{d_{all}+\sqrt{z/n}\}.
\tag{2}
\]

All product coefficients are at most `B0^4` and are dominated by `K_cmp`.

## Approximate objective comparison

Comparing the M1 `tau_n` minimizer with `m0(X_1:n)` yields

\[
\|\widehat m-m_0\|_n
\le K_{obj}\{d_{all}+\sqrt{z/n}
+\sqrt{\tau_n/\lambda_R}\},
\tag{3}
\]

and

\[
H_\pi(\widehat m)
\le K_{obj}\{\bar t^2+\lambda_Rd_{all}^2
+\lambda_Rz/n+\tau_n\}.
\tag{4}
\]

Again `lambda_R d_all^2=K_lambda bar_t^2` and `lambda_R<=1/16`.

## Propensity-side calibration

For a represented `f in partial G_pi`, insert and subtract `Pm0f` between
the two empirical samples. C03 controls the two centered pieces and the
definition of `H_pi` controls the remaining empirical difference. C02 then
converts the empirical square. The result is

\[
|P_{n,1}\{(m_0-\widehat m)f\}|
\le K_{cal}\{\|f\|_2^2+\bar t^2
+\lambda_Rd_{all}^2+z/n+\tau_n\}.
\tag{5}
\]

This is the R-specific, two-sample calibration. It is not obtained by
renaming the O variables.

## Denominator

Put `e_pi=hat_pi-pi0`. Conditional on `D2`,

\[
P_{n,1}(T-\widehat\pi)^2
=v+\|e_\pi\|_2^2+Delta_n.
\]

Decompose `e_pi=(hat_pi-g_pi)+(g_pi-pi0)` and apply C02--C03 plus bounded
Bernstein to the fixed approximation term. The frozen event gives
`|Delta_n|<=v_/2`, hence

\[
P_{n,1}(T-\widehat\pi)^2\ge v_/2.
\tag{6}
\]

The truncation is inactive on this event and the upper bound is at most
`K_den`. This proves C08--C10 and C12 without a same-reference-class
assumption.

